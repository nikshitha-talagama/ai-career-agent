
import json
import re

from llm_client import client, MODEL


TECHNICAL_SKILLS = [
    "Java", "Spring Boot", "Python", "JavaScript",
    "TypeScript", "React", "Next.js", "Node.js",
    "SQL", "MySQL", "PostgreSQL", "MongoDB",
    "REST APIs", "Docker", "Kubernetes",
    "AWS", "AWS Lambda", "AWS Bedrock",
    "Git", "GitHub", "FastAPI", "Django",
    "HTML", "CSS", "Machine Learning",
    "Deep Learning", "NLP", "LLM",
    "Redis", "Firebase", "Supabase"
]


# Words indicating preferred or optional skills
PREFERRED_KEYWORDS = [
    "preferred",
    "preferably",
    "nice to have",
    "nice-to-have",
    "bonus",
    "a plus",
    "good to have",
    "good-to-have",
    "desirable",
    "ideally",
    "optional"
]



def extract_skills_locally(description):

    text = description.lower()

    required_skills = []
    preferred_skills = []

    # Split description into individual sentences
    sentences = re.split(r'(?<=[.!?])\s+|\n+', text)

    for skill in TECHNICAL_SKILLS:

        skill_lower = skill.lower()

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill_lower)
            + r"(?![a-z0-9])"
        )

        found = False
        is_preferred = False

        for sentence in sentences:

            if re.search(pattern, sentence):

                found = True

                if any(
                    keyword in sentence
                    for keyword in PREFERRED_KEYWORDS
                ):
                    is_preferred = True

        if found:
            if is_preferred:
                preferred_skills.append(skill)
            else:
                required_skills.append(skill)

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills
    }


def extract_job_skills(description):

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
Extract technical skills from the job description.

Separate them into required and preferred skills.

Required skills:
Technologies and abilities explicitly required
or expected for the position.

Preferred skills:
Technologies described as preferred, optional,
a bonus, nice to have, or desirable.

Do not invent skills.

Return ONLY valid JSON in this format:

{
    "required_skills": [],
    "preferred_skills": []
}

Use concise skill names.
Do not explain your reasoning.
"""
                },
                {
                    "role": "user",
                    "content": description[:3000]
                }
            ],
            max_tokens=1500,
            temperature=0
        )

        content = response.choices[0].message.content

        if content:

            match = re.search(
                r"\{.*\}",
                content,
                re.DOTALL
            )

            if match:

                extracted = json.loads(match.group())

                required = extracted.get(
                    "required_skills", []
                )

                preferred = extracted.get(
                    "preferred_skills", []
                )

                if isinstance(required, list) and isinstance(preferred, list):

                    return {
                        "required_skills": required,
                        "preferred_skills": preferred
                    }

    except Exception as e:

        print(
            f"LLM unavailable. "
            f"Using local extraction: {e}"
        )

    return extract_skills_locally(description)
