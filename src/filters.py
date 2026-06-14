class UniversalFilterEngine:
    def __init__(self, job_config):
        self.excluded_companies = {
            company.casefold() for company in job_config.get("exclusion_list", [])
        }

    def filter_candidate(self, candidate):
        profile = candidate.get("profile", {})
        current_company = str(profile.get("current_company", "")).strip()

        if current_company.casefold() in self.excluded_companies:
            return {
                "disqualified": True,
                "reasoning": f"Excluded current employer: {current_company}",
            }

        return {
            "disqualified": False,
            "reasoning": "Passed mandatory employer filter",
        }
