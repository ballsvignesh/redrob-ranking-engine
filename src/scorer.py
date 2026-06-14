class ApexScoringEngine:
    PROFICIENCY_WEIGHTS = {
        "beginner": 0.5,
        "intermediate": 0.75,
        "advanced": 1.0,
        "expert": 1.0,
    }

    def __init__(self, job_config):
        self.core_competencies = {
            competency.casefold()
            for competency in job_config.get("core_competencies", [])
        }

    def score_candidate(self, candidate):
        profile = candidate.get("profile", {})
        skills = candidate.get("skills", [])
        signals = candidate.get("redrob_signals", {})

        matched_skills = []
        skill_score = 0.0
        for skill in skills:
            name = str(skill.get("name", "")).casefold()
            if name not in self.core_competencies:
                continue
            matched_skills.append(name)
            proficiency = str(skill.get("proficiency", "")).casefold()
            skill_score += self.PROFICIENCY_WEIGHTS.get(proficiency, 0.5)

        competency_score = min(skill_score / max(len(self.core_competencies), 1), 1.0)
        experience_score = min(
            max(float(profile.get("years_of_experience", 0) or 0), 0) / 10.0,
            1.0,
        )
        completeness_score = min(
            max(float(signals.get("profile_completeness_score", 0) or 0), 0) / 100.0,
            1.0,
        )
        assessment_values = [
            float(value)
            for value in signals.get("skill_assessment_scores", {}).values()
            if isinstance(value, (int, float))
        ]
        assessment_score = (
            min(max(sum(assessment_values) / len(assessment_values), 0) / 100.0, 1.0)
            if assessment_values
            else 0.0
        )

        # Core skills dominate; experience and verified profile signals break ties.
        return 100.0 * (
            0.65 * competency_score
            + 0.15 * experience_score
            + 0.10 * completeness_score
            + 0.10 * assessment_score
        )
