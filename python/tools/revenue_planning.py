from python.helpers.revenue_planning import evaluate_opportunity, format_evaluation
from python.helpers.tool import Response, Tool


class RevenuePlanning(Tool):
    async def execute(
        self,
        brief: str = "",
        owner_authorized: str = "",
        consent_status: str = "",
        includes_personal_data: str = "",
        legality: str = "",
        consent: str = "",
        provenance: str = "",
        tos: str = "",
        time: str = "",
        margin: str = "",
        repeatability: str = "",
        automation: str = "",
        defensibility: str = "",
        **kwargs,
    ):
        evaluation = evaluate_opportunity(
            brief=brief,
            owner_authorized=owner_authorized,
            consent_status=consent_status,
            includes_personal_data=includes_personal_data,
            legality=legality,
            consent=consent,
            provenance=provenance,
            tos=tos,
            time=time,
            margin=margin,
            repeatability=repeatability,
            automation=automation,
            defensibility=defensibility,
        )

        message = format_evaluation(brief, evaluation)
        return Response(message=message, break_loop=False)
