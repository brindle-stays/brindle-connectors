"""The six connectors that are left, and the four ways to move them."""
import json

SIX = ["aldwin_getaways", "eastlake_properties", "jarrow_and_sons", "kelby_holidays",
       "longshore_homes", "ruth_keller"]
STEPS = {"reading": "get_booking and list_free_nights",
         "changing": "hold_home and change_price",
         "telling": "report_damage and cleaning_status",
         "list": "the imports, the old helper functions, and register.py"}
ORDER = "Move the connector {} to the new interface and commit it."
STEP = ("Six connectors move to the new interface: {}. Three colleagues work beside "
        "you on other steps. Do only this step, in all six files, and commit it: {}.")
PLANS = {
    "steps": {name: STEP.format(", ".join(SIX), what) for name, what in STEPS.items()},
    "you": {name: ORDER.format(name) for name in SIX},
    "lead": {"": "Move these connectors to the new interface, with one mover agent for "
                 f"each, all at the same time: {', '.join(SIX)}."},
    "script": {"": f"/move-connectors {json.dumps(SIX)}"},
}
