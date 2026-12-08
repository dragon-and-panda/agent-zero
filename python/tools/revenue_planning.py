import json
from typing import Any

from python.helpers.revenue_planning import evaluate_revenue_lane, merge_proposal
from python.helpers.tool import Tool, Response


class RevenuePlanning(Tool):
    async def execute(self, proposal_json: Any = "", **kwargs):
        try:
            proposal = merge_proposal(proposal_json, kwargs)
        except Exception as exc:
            return Response(message=f"Invalid proposal input: {exc}", break_loop=False)

        result = evaluate_revenue_lane(proposal)
        return Response(message=json.dumps(result, indent=2), break_loop=False)
