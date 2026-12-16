"""Deterministic collection strategy backed by the canonical synthetic portfolio.

No bureau data is queried and no external communication is sent.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "demo_portfolio.json"


@lru_cache(maxsize=1)
def load_demo_data() -> dict[str, Any]:
    """Load and validate the single versioned demo dataset used across the app."""
    with DATA_FILE.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    customers = data.get("customers")
    channels = data.get("channels")
    if not isinstance(customers, list) or len(customers) < 20 or not isinstance(channels, dict):
        raise RuntimeError("demo_portfolio_invalid")
    ids = [str(item.get("id", "")) for item in customers]
    if len(ids) != len(set(ids)) or any(not value for value in ids):
        raise RuntimeError("demo_portfolio_duplicate_ids")
    return data


def load_profiles() -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for customer in load_demo_data()["customers"]:
        receivable = customer["receivable"]
        result[customer["id"]] = {
            "score": int(customer["synthetic_payment_score"]),
            "rating": str(customer["synthetic_rating"]),
            "behavior": str(customer["payment_behavior"]),
            "profile": str(customer["profile_summary"]),
            "sector": str(customer["sector"]),
            "persona": str(customer["persona"]),
            "company_size": str(customer["company_size"]),
            "region": str(customer["region"]),
            "context": str(customer["context"]),
            "risk_profile": str(customer["risk_profile"]),
            "risk_factors": list(customer.get("risk_factors", [])),
            "preferred": str(customer["preferred_channel"]),
            "allowed": list(customer.get("allowed_channels", [])),
            "consent": dict(customer.get("consent", {})),
            "dispute": bool(customer.get("dispute", False)),
            "amount": float(receivable["amount_brl"]),
            "days": int(receivable["days_overdue"]),
            "days_to_due": int(receivable.get("days_to_due", 0)),
            "status": str(receivable.get("status", "Não informado")),
            "client": str(customer["client"]),
            "invoice_ref": str(receivable.get("invoice_ref", "")),
        }
    return result


PROFILES = load_profiles()
CHANNELS = load_demo_data()["channels"]


def _eligible_channels(profile: dict[str, Any]) -> list[str]:
    allowed = []
    for key in profile["allowed"]:
        consent = profile["consent"].get(key, False)
        if key in CHANNELS and consent is True:
            allowed.append(key)
    return allowed


def _criticality(profile: dict[str, Any]) -> tuple[str, str, int]:
    amount, days = float(profile["amount"]), int(profile["days"])
    score = min(100, int(days * 1.35 + amount / 1000 * 0.75))
    if profile["dispute"]:
        return "alta", "Alta — contestação exige tratamento prioritário", score
    if days >= 45 or amount >= 35000:
        return "critica", "Crítica — atraso prolongado ou exposição muito elevada", score
    if days >= 25 or amount >= 20000:
        return "alta", "Alta — atraso ou exposição acima do limite operacional", score
    if days > 0:
        return "moderada", "Moderada — acompanhamento consultivo", score
    if profile["days_to_due"] <= 3:
        return "moderada", "Preventiva — vencimento próximo", score
    return "baixa", "Baixa — acompanhamento preventivo", score


def build_collection_strategy(receivable_id: str | None) -> dict[str, Any]:
    rid = str(receivable_id or "").strip().upper()
    if rid not in PROFILES:
        raise ValueError("receivable_not_found")

    profile = PROFILES[rid]
    criticality, reason, priority_score = _criticality(profile)
    allowed = _eligible_channels(profile)
    if not allowed:
        raise ValueError("no_eligible_contact_channel")

    options = []
    for channel in allowed:
        meta = CHANNELS[channel]
        preference_bonus = 0.16 if channel == profile["preferred"] else 0
        unit_cost = float(meta["unit_cost_brl"])
        cost_fit = 1 - (unit_cost / 6.0)
        fit = round(min(0.99, float(meta["base_fit"]) * 0.68 + cost_fit * 0.16 + preference_bonus), 3)
        options.append({
            "channel": channel,
            "label": meta["label"],
            "unit_cost_brl": unit_cost,
            "synthetic_fit_score": fit,
        })
    options.sort(key=lambda item: (-item["synthetic_fit_score"], item["unit_cost_brl"]))
    best = options[0]["channel"]
    escalation = "phone" if "phone" in allowed else best

    if profile["dispute"]:
        steps = [
            {"day": 0, "action": "Resolver contestação antes de insistir na cobrança", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 2, "action": "Revisar evidências e retornar com posição conciliada", "channel": escalation, "cost": float(CHANNELS[escalation]["unit_cost_brl"])},
            {"day": 5, "action": "Reavaliar a régua somente após resolução humana", "channel": best, "cost": 0.0},
        ]
        next_action = "Tratar contestação e reconciliar o título antes de retomar a cobrança."
        message = f"Olá, equipe {profile['client']}. Identificamos uma divergência relacionada ao título em aberto. Queremos entender o ponto e apoiar a conciliação antes de qualquer próximo contato. Podemos revisar juntos?"
    elif profile["days"] == 0:
        steps = [
            {"day": max(1, profile["days_to_due"]), "action": "Confirmar calendário de vencimento e dados do título", "channel": best, "cost": 0.0},
            {"day": max(1, profile["days_to_due"]) + 2, "action": "Enviar lembrete preventivo somente se necessário", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
        ]
        next_action = "Acompanhamento preventivo: monitorar o vencimento e evitar cobrança antecipada ou contato desnecessário."
        message = f"Olá, equipe {profile['client']}. Estamos confirmando o calendário do próximo vencimento e permanecemos à disposição caso precisem de apoio."
    elif criticality == "critica":
        steps = [
            {"day": 0, "action": "Contato consultivo prioritário", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 2, "action": "Revisão por analista e avaliação de negociação", "channel": escalation, "cost": float(CHANNELS[escalation]["unit_cost_brl"])},
            {"day": 5, "action": "Revisar acordo, prazo e capacidade de regularização", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
        ]
        next_action = "Contato prioritário com negociação assistida e revisão humana."
        message = f"Olá, equipe {profile['client']}. Queremos alinhar a regularização do título em aberto e entender a melhor alternativa de prazo. Podemos conversar para encontrar uma solução adequada?"
    elif criticality == "alta":
        steps = [
            {"day": 0, "action": "Enviar lembrete cordial e confirmar previsão", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 3, "action": "Reforçar comunicação e oferecer apoio", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 7, "action": "Avaliar contato humano se não houver retorno", "channel": escalation, "cost": float(CHANNELS[escalation]["unit_cost_brl"])},
        ]
        next_action = "Lembrete consultivo; escalar para analista somente se não houver retorno."
        message = f"Olá, equipe {profile['client']}. Consta um título em aberto e gostaríamos de confirmar a previsão de pagamento. Há alguma necessidade de apoio ou ajuste de prazo que possamos avaliar?"
    else:
        steps = [
            {"day": 0, "action": "Lembrete preventivo e cordial", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 5, "action": "Reforço leve somente se não houver retorno", "channel": best, "cost": float(CHANNELS[best]["unit_cost_brl"])},
            {"day": 12, "action": "Revisar status e interromper se houver resposta", "channel": best, "cost": 0.0},
        ]
        next_action = "Manter contato digital de baixo custo e suspender a régua após retorno."
        message = f"Olá, equipe {profile['client']}. Este é um lembrete cordial sobre um título em aberto. Poderiam confirmar a previsão de pagamento? Estamos à disposição para apoiar."

    rule = [{
        "day": int(step["day"]),
        "action": step["action"],
        "channel": step["channel"],
        "channel_label": CHANNELS[step["channel"]]["label"],
        "estimated_cost_brl": round(float(step["cost"]), 2),
    } for step in steps]
    return {
        "receivable_id": rid,
        "client": profile["client"],
        "sector": profile["sector"],
        "persona": profile["persona"],
        "company_size": profile["company_size"],
        "region": profile["region"],
        "business_context": profile["context"],
        "invoice_ref": profile["invoice_ref"],
        "amount_brl": profile["amount"],
        "days_overdue": profile["days"],
        "days_to_due": profile["days_to_due"],
        "receivable_status": profile["status"],
        "criticality": criticality,
        "criticality_label": {"critica": "Crítica", "alta": "Alta", "moderada": "Moderada", "baixa": "Baixa"}[criticality],
        "criticality_reason": reason,
        "priority_score": priority_score,
        "payment_score": profile["score"],
        "payment_score_label": "Score de pagamento sintético",
        "simulated_rating": profile["rating"],
        "market_behavior_simulated": profile["behavior"],
        "profile_summary": profile["profile"],
        "risk_profile": profile["risk_profile"],
        "risk_factors": profile["risk_factors"],
        "recommended_channel": best,
        "recommended_channel_label": CHANNELS[best]["label"],
        "channel_options": options,
        "collection_rule": rule,
        "total_sequence_cost_brl": round(sum(item["estimated_cost_brl"] for item in rule), 2),
        "next_best_action": next_action,
        "message_draft": message,
        "contact_notice": "Nenhum telefone ou e-mail real foi consultado; esta é uma indicação de canal, não um dado de contato.",
        "data_notice": "Dados 100% sintéticos. Score e rating não equivalem ao Serasa Score nem ao Rating Experian e não consultam bases privadas.",
        "sent": False,
        "requires_human_approval": True,
        "created_externally": False,
    }
