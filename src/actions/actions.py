"""Custom actions and connectors for the ai-chatbot scaffold.

Each action is designed to be privacy-aware and framework-agnostic enough to swap
with your APIs. Replace placeholders with business logic before production.
"""

from __future__ import annotations

import asyncio
import logging
import os
from dataclasses import dataclass
from typing import Any, Dict, List, Text

import httpx
from rasa_sdk import Action, Tracker
from rasa_sdk.events import EventType, SlotSet
from rasa_sdk.executor import CollectingDispatcher

from .pii_utils import detect_pii, redact_pii, hash_pii

logger = logging.getLogger(__name__)


@dataclass
class ConnectorConfig:
    base_url: str
    api_key: str | None = None
    timeout_s: float = 5.0


async def safe_post(url: str, json: Dict[str, Any], config: ConnectorConfig) -> Dict[str, Any]:
    """Retry-friendly POST with simple backoff and redaction in logs."""
    retries = 2
    for attempt in range(retries + 1):
        try:
            headers = {"Authorization": f"Bearer {config.api_key}"} if config.api_key else {}
            async with httpx.AsyncClient(timeout=config.timeout_s) as client:
                resp = await client.post(url, json=json, headers=headers)
                resp.raise_for_status()
                return resp.json()
        except Exception as exc:  # noqa: BLE001
            if attempt == retries:
                logger.warning("Connector POST failed after retries: %s", exc)
                raise
            await asyncio.sleep(0.5 * (attempt + 1))
    return {}


class ActionProvideFAQ(Action):
    def name(self) -> Text:
        return "action_provide_faq"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        # Placeholder FAQ retrieval with provenance metadata
        question = tracker.latest_message.get("text", "").lower()
        answer = "Here's a general answer based on our FAQ template."
        dispatcher.utter_message(answer)
        return [SlotSet("provenance", "faq-kb-v1"), SlotSet("intent_source", question)]


class ActionScheduleAppointment(Action):
    def name(self) -> Text:
        return "action_schedule_appointment"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        service = tracker.get_slot("service_type")
        date = tracker.get_slot("appointment_date")
        time = tracker.get_slot("appointment_time")
        contact = tracker.get_slot("contact_method")

        pii_hits = detect_pii(contact or "")
        safe_contact = redact_pii(contact or "") if pii_hits else contact

        payload = {
            "service": service,
            "date": date,
            "time": time,
            "contact": safe_contact,
        }
        try:
            scheduler_cfg = ConnectorConfig(
                base_url=os.getenv("SCHEDULING_API_URL", "https://api.placeholder/schedule"),
                api_key=os.getenv("SCHEDULING_API_KEY"),
            )
            await safe_post(f"{scheduler_cfg.base_url}/appointments", payload, scheduler_cfg)
            dispatcher.utter_message(
                f"Booked {service} on {date} at {time}. We'll follow up via {safe_contact or 'your chosen channel'}."
            )
        except Exception:
            dispatcher.utter_message(
                "I couldn't confirm the booking right now. I can try again later or connect you to a human."
            )
        return []


class ActionScoreLead(Action):
    def name(self) -> Text:
        return "action_score_lead"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        budget = tracker.get_slot("budget")
        service = tracker.get_slot("service_type")
        contact = tracker.get_slot("contact_method")

        contact_hash = hash_pii(contact or "") if contact else None
        score = 0.7 if budget and float(str(budget)) >= 5000 else 0.4

        lead_payload = {
            "service": service,
            "budget": budget,
            "contact_hash": contact_hash,
        }
        try:
            crm_cfg = ConnectorConfig(
                base_url=os.getenv("CRM_API_URL", "https://api.placeholder/crm"),
                api_key=os.getenv("CRM_API_KEY"),
            )
            await safe_post(f"{crm_cfg.base_url}/leads", lead_payload, crm_cfg)
        except Exception:
            logger.info("CRM enrichment skipped; proceeding with local score only")

        dispatcher.utter_message(
            f"Thanks! Based on what you shared, you're a level {score:.1f} lead. Want a human follow-up?"
        )
        return [SlotSet("lead_score", score)]


class ActionHandleOptOut(Action):
    def name(self) -> Text:
        return "action_handle_opt_out"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        dispatcher.utter_message("Understood. I will minimize data retention for this session.")
        return [SlotSet("opt_out", True), SlotSet("contact_method", None), SlotSet("email", None), SlotSet("phone", None)]


class ActionLogConsent(Action):
    def name(self) -> Text:
        return "action_log_consent"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        if tracker.get_intent_of_latest_message() == "provide_consent":
            dispatcher.utter_message("Thank you. I'll proceed and keep data minimal.")
            return [SlotSet("consent_given", True)]
        dispatcher.utter_message("Before we continue, I only store details needed to help you.")
        return []


class ActionDefaultFallback(Action):
    def name(self) -> Text:
        return "action_default_fallback"

    async def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        dispatcher.utter_message(
            "I'm not confident I understood that. Can you rephrase or choose: FAQ, booking, or human support?"
        )
        return []
