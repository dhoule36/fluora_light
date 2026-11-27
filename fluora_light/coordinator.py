import asyncio
import datetime as dt
from enum import StrEnum
import json
import time

from aiocoap import CON, Context, Message, NON, POST, PUT
from homeassistant.components.light import ATTR_BRIGHTNESS, ATTR_EFFECT
from homeassistant.helpers import device_registry, event
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    COAP_PARAMETER_PATH,
    COAP_PROTOCOL_VERSION,
    COLOR_EFFECTS,
    CONF_HOSTNAME,
    CONF_NAME,
    CONF_PORT,
    DEFAULT_FALLBACK_IP,
    DEFAULT_PORT,
    DOMAIN,
    EFFECT_AUTO,
    EFFECT_WHITE,
    LOGGER,
    MODE_AUTO,
    MODE_MANUAL,
    PARAM_ID_BRIGHTNESS,
    PARAM_ID_MODE,
    PARAM_ID_POWER,
    PARAM_ID_SATURATION,
)


class LightState(StrEnum):
    """Light state keys."""

    BRIGHTNESS = ATTR_BRIGHTNESS
    POWER = "power"
    EFFECT = ATTR_EFFECT


class LightCoordinator(DataUpdateCoordinator):
    """Manage CoAP communication and state for a Fluora light."""

    def __init__(self, hass, device_id, conf):
        self.hass = hass
        self.name = conf[CONF_NAME]
        self.device_name = self.name
        self.device_id = device_id
        self.hostname = conf.get(CONF_HOSTNAME, "")
        self.port = 5683
        self._normal_poll_interval = 300
        self._fast_poll_interval = 5
        self._fast_poll_count = -1
        self._initialized = False
        self._unsub_update_state: event.CALLBACK_TYPE | None = None
        self._coap_context: Context | None = None
        self._io_lock = asyncio.Lock()

        super().__init__(
            hass,
            LOGGER,
            name="Fluora Light: " + self.name,
            update_interval=dt.timedelta(seconds=30),
            update_method=self.async_update,
        )

        self.ip_address = DEFAULT_FALLBACK_IP
        self.data = {
            LightState.BRIGHTNESS: 255,
            LightState.POWER: True,
            LightState.EFFECT: EFFECT_AUTO,
        }

    @property
    def state(self) -> dict:
        return self.data

    def _set_poll_mode(self, fast: bool) -> None:
        self._fast_poll_count = 0 if fast else -1
        interval = self._fast_poll_interval if fast else self._normal_poll_interval
        self.update_interval = dt.timedelta(seconds=interval)
        self._schedule_refresh()

    async def _resolve_target_ip(self) -> str:
        """Resolve hostname without blocking the event loop, falling back to static IP."""
        if self.hostname:
            try:
                loop = asyncio.get_running_loop()
                addr_info = await asyncio.wait_for(
                    loop.getaddrinfo(self.hostname, self.port),
                    timeout=3.0,
                )
                if addr_info:
                    resolved = addr_info[0][4][0]
                    if resolved:
                        return resolved
            except Exception as err:
                LOGGER.debug(
                    "Hostname lookup for %s failed (%s); using fallback %s",
                    self.hostname,
                    err,
                    DEFAULT_FALLBACK_IP,
                )
        return DEFAULT_FALLBACK_IP

    async def _ensure_coap_context(self) -> Context:
        """Create a reusable aiocoap client context if needed."""
        if self._coap_context is None:
            self._coap_context = await Context.create_client_context()
        return self._coap_context

    async def async_disconnect(self) -> None:
        """Close the CoAP client context cleanly."""
        async with self._io_lock:
            if self._coap_context is not None:
                await self._coap_context.shutdown()
                self._coap_context = None
            self._initialized = False

    async def async_update(self) -> dict:
        """Refresh target IP and initialize CoAP client."""
        if not self._initialized:
            await self._initialize()
        else:
            self.ip_address = await self._resolve_target_ip()
        return self.data

    async def _initialize(self) -> None:
        """Initialize connection state and device registry metadata."""
        async with self._io_lock:
            try:
                self.ip_address = await self._resolve_target_ip()
                await self._ensure_coap_context()
                self._initialized = True
                self._set_poll_mode(fast=True)

                reg = device_registry.async_get(self.hass)
                device_entry = None
                if self.device_id:
                    device_entry = reg.async_get(self.device_id)
                if device_entry is None and self.hostname:
                    device_entry = reg.async_get_device(
                        identifiers={(DOMAIN, self.hostname)}
                    )

                if device_entry is not None:
                    reg.async_update_device(
                        device_entry.id,
                        name=self.name,
                        manufacturer="Fluora",
                        hw_version="PixelAir 3",
                    )
                else:
                    LOGGER.debug(
                        "No device registry entry found for %s (device_id=%s, hostname=%s); skipping device metadata update",
                        self.name,
                        self.device_id,
                        self.hostname,
                    )

                LOGGER.debug(
                    "Initialized Fluora CoAP coordinator for %s at %s:%s",
                    self.name,
                    self.ip_address,
                    self.port,
                )
            except Exception as err:
                LOGGER.warning(
                    "Failed to initialize Fluora CoAP coordinator for %s: %s",
                    self.ip_address,
                    err,
                )

    async def _send_parameter_request(
        self,
        param_id: str,
        value: float | int | bool | str,
        *,
        method_name: str = "PUT",
        confirmable: bool = False,
    ) -> bool:
        """Send a CoAP POST or PUT to /parameter."""
        self.ip_address = await self._resolve_target_ip()
        ctx = await self._ensure_coap_context()

        now_s = int(time.time())
        now_ms = int(time.time() * 1000)
        normalized_method = method_name.upper()
        body = {
            "protocol": COAP_PROTOCOL_VERSION,
            "type": "parameter",
            "method": normalized_method,
            "timestamp": now_s,
            "request_id": now_ms,
            "payload": {
                "id": param_id,
                "value": value,
            },
        }
        payload_bytes = json.dumps(body, separators=(",", ":")).encode("utf-8")
        uri = f"coap://{self.ip_address}:{self.port}/{COAP_PARAMETER_PATH}"

        coap_code = POST if normalized_method == "POST" else PUT
        coap_mtype = CON if confirmable else NON

        request = Message(code=coap_code, mtype=coap_mtype, payload=payload_bytes, uri=uri)
        requester = ctx.request(request)
        try:
            response = await asyncio.wait_for(requester.response, timeout=2.0)
            LOGGER.debug("CoAP response from %s: %s", uri, response.code)
        except asyncio.TimeoutError:
            LOGGER.debug("CoAP %s sent to %s (no response payload)", normalized_method, uri)
        except Exception as err:
            LOGGER.warning("CoAP %s to %s encountered error: %s", normalized_method, uri, err)
            return False
        return True

    async def async_update_state(self, key: LightState, value) -> bool:
        return await self._async_update_state(key, value)

    async def _async_update_state_debounced(self, date, key: LightState, value) -> bool:
        self._unsub_update_state = None
        LOGGER.debug(
            "_async_update_state_debounced date:%s, %s - %s", date, key, value
        )
        return await self._async_update_state(key, value)

    async def _async_update_state(self, key: LightState, value) -> bool:
        async with self._io_lock:
            if not self._initialized:
                await self._initialize()

            if key == LightState.BRIGHTNESS:
                normalized_value = max(0.0, min(1.0, float(value) / 255.0))
                sent = await self._send_parameter_request(
                    PARAM_ID_BRIGHTNESS,
                    normalized_value,
                    method_name="PUT",
                    confirmable=False,
                )
                if not sent:
                    return False

            elif key == LightState.EFFECT:
                if value == EFFECT_AUTO:
                    sent = await self._send_parameter_request(
                        PARAM_ID_MODE,
                        MODE_AUTO,
                        method_name="POST",
                        confirmable=True,
                    )
                    if not sent:
                        return False
                elif value == EFFECT_WHITE:
                    sent = await self._send_parameter_request(
                        PARAM_ID_MODE,
                        MODE_MANUAL,
                        method_name="POST",
                        confirmable=True,
                    )
                    if not sent:
                        return False
                    await asyncio.sleep(0.1)
                    sent = await self._send_parameter_request(
                        PARAM_ID_SATURATION,
                        0.0,
                        method_name="PUT",
                        confirmable=False,
                    )
                    if not sent:
                        return False
                elif value in COLOR_EFFECTS:
                    sent = await self._send_parameter_request(
                        PARAM_ID_MODE,
                        MODE_MANUAL,
                        method_name="POST",
                        confirmable=True,
                    )
                    if not sent:
                        return False
                    await asyncio.sleep(0.1)
                    sent = await self._send_parameter_request(
                        PARAM_ID_SATURATION,
                        1.0,
                        method_name="PUT",
                        confirmable=False,
                    )
                    if not sent:
                        return False
                else:
                    LOGGER.warning("Effect %s not yet mapped for CoAP parameter control", value)
                    return False

            elif key == LightState.POWER:
                sent = await self._send_parameter_request(
                    PARAM_ID_POWER,
                    bool(value),
                    method_name="POST",
                    confirmable=True,
                )
                if not sent:
                    return False

            else:
                return False

            self.data[key] = value
            LOGGER.info("async_update_state: %s - %s", key, value)
            self.async_set_updated_data(self.data)
            self._set_poll_mode(fast=True)
            return True