import json
import random
from datetime import datetime, timedelta
from pathlib import Path

SEED = 42

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "synthetic"

END_DATE = datetime(2026, 12, 23)
START_DATE = END_DATE - timedelta(days=180)

MAX_CANDIDATES = 300
MAX_JOB_POSTINGS = 60
MAX_APPLICATION_OUTCOMES = 1200


# NOTE: these constants are AI-Generated
CITIES = [
    "Skardu",
    "Gilgit",
    "Islamabad",
    "Rawalpindi",
    "Lahore",
    "Karachi",
    "Peshawar",
    "Quetta",
    "Multan",
    "Faisalabad",
    "Abbottabad",
    "Hunza",
    "Muzaffarabad",
    "Sialkot",
    "Hyderabad",
]
SKILLS = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "TypeScript",
    "Go",
    "Rust",
    "C#",
    "PHP",
    "SQL",
    "CMake",
    "FastAPI",
    "Django",
    "Flask",
    "Node.js",
    "Express.js",
    "Spring Boot",
    "ASP.NET",
    "HTML",
    "CSS",
    "React",
    "Next.js",
    "Vue.js",
    "Tailwind CSS",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "SQLite",
    "Redis",
    "Git",
    "GitHub",
    "Docker",
    "Linux",
    "AWS",
    "Azure",
    "CI/CD",
    "Kubernetes",
    "Machine Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Pytest",
    "Selenium",
    "REST APIs",
]

SKILL_VARIATIONS = {
    "JavaScript": ["javascript", "JS"],
    "Node.js": ["NodeJS", "node js"],
    "PostgreSQL": ["postgres", "Postgres"],
    "C++": ["cpp", "c plus plus"],
    "FastAPI": ["fastapi", "Fast Api"],
    "MySQL": ["mysql", "my sql"],
    "React": ["react", "ReactJS"],
    "Docker": ["docker", "Docker "],
}

RESUME_TEMPLATES = [
    (
        "Recent Computer Science graduate with knowledge "
        "of {skills}. Interested in software development "
        "and building practical applications."
    ),
    (
        "Junior software developer with {years_exp} years "
        "of experience working with {skills}. Experienced "
        "in developing and maintaining applications."
    ),
    (
        "Backend developer experienced in {skills}. "
        "Worked on API development, database integration "
        "and server-side application development."
    ),
    (
        "Software engineer with {years_exp} years of "
        "experience in software development. Skilled in "
        "{skills} and experienced in production applications."
    ),
    (
        "Computer Science graduate with experience in "
        "{skills}. Interested in data processing, "
        "analysis and machine learning."
    ),
    (
        "Developer with practical experience in {skills}. "
        "Focused on writing maintainable code and "
        "developing reliable software."
    ),
]

JOB_TITLE_N_REQUIREMENTS = {
    "Python Backend Developer": {
        "required": ["Python", "FastAPI", "SQL"],
        "preferred": ["Docker", "Redis", "Git"],
    },
    "Java Backend Developer": {
        "required": ["Java", "Spring Boot", "SQL"],
        "preferred": ["Docker", "Git", "AWS"],
    },
    "Full Stack Developer": {
        "required": ["JavaScript", "HTML", "CSS"],
        "preferred": ["React", "Node.js", "PostgreSQL"],
    },
    "Frontend Developer": {
        "required": ["JavaScript", "HTML", "CSS"],
        "preferred": ["React", "TypeScript", "Tailwind CSS"],
    },
    "React Developer": {
        "required": ["JavaScript", "React", "HTML"],
        "preferred": ["TypeScript", "Next.js", "CSS"],
    },
    "Data Analyst": {
        "required": ["Python", "SQL", "Pandas"],
        "preferred": ["NumPy", "Scikit-learn", "Data Analysis"],
    },
    "Machine Learning Engineer": {
        "required": ["Python", "Machine Learning", "NumPy"],
        "preferred": ["Scikit-learn", "Pandas", "SQL"],
    },
    "DevOps Engineer": {
        "required": ["Linux", "Docker", "Git"],
        "preferred": ["AWS", "Kubernetes", "CI/CD"],
    },
    "QA Automation Engineer": {
        "required": ["Python", "Pytest", "Git"],
        "preferred": ["Selenium", "Docker", "REST APIs"],
    },
    "Software Engineer": {
        "required": ["Python", "Git", "SQL"],
        "preferred": ["Docker", "Linux", "Java"],
    },
    "C++ Developer": {
        "required": ["C++", "Git", "Linux"],
        "preferred": ["CMake", "Python", "Rust"],
    },
    "Cloud Engineer": {
        "required": ["AWS", "Linux", "Docker"],
        "preferred": ["Kubernetes", "CI/CD", "Python"],
    },
    "Database Administrator": {
        "required": ["SQL", "PostgreSQL", "MySQL"],
        "preferred": ["Redis", "Linux", "Python"],
    },
    "Mobile App Developer": {
        "required": ["Java", "JavaScript", "Git"],
        "preferred": ["React", "REST APIs", "MongoDB"],
    },
    "Systems Programmer": {
        "required": ["C++", "Linux", "Git"],
        "preferred": ["Rust", "Python", "Docker"],
    },
}

SKILL_NORMALIZATION = {
    variation.lower().strip(): skill
    for skill, variations in SKILL_VARIATIONS.items()
    for variation in [skill, *variations]
}

def normalize_skills(skills):
    return {
        SKILL_NORMALIZATION.get(skill.lower().strip(), skill)
        for skill in skills
    }

def make_messy(skills, rand):
    result = []

    for skill in skills:
        if skill in SKILL_VARIATIONS and rand.random() < 0.4:
            skill = rand.choice(SKILL_VARIATIONS[skill])

        result.append(skill)

    return result


def determine_shortlisting(job, candidate):

    candidate_skills = normalize_skills(candidate["raw_skills"])
    required_skills = normalize_skills(job["required_skills"])
    preferred_skills = normalize_skills(job["preferred_skills"])

    required_match = len(candidate_skills & required_skills) / len(
        required_skills
    )

    preferred_match = len(candidate_skills & preferred_skills) / len(
        preferred_skills
    )

    match_score = (required_match * 0.7) + (preferred_match * 0.3)

    return int(match_score >= 0.5)


def generate_sample_data(seed: int = SEED) -> tuple:
    """
    Generates synthetic data for
        300 candidates (candidate_id, city, years_exp, raw_skills, resume_text),
        60 job postings (job_id, title, required_skills, preferred_skills, created_at),
        1200 application outcomes (candidate_id, job_id, applied_at, shortlisted 0/1)
    spanning 6 months of timestamps.

    Args:
        seed (int, optional): seed for random.Random(). Defaults to SEED.

    Returns:
        tuple: contains 3 records/items(candidates, job postings and application outcomes) of type list[dict[str, any]]
    """

    # Pre define the required lists
    candidates = []
    job_postings = []
    application_outcomes = []

    # Initialize the random object with a seed
    rand = random.Random(seed)

    # 1. Candidates
    for i in range(MAX_CANDIDATES):
        if rand.random() < 0.35:
            _cyears_exp = rand.choice([0, 1])
            skill_count = rand.randint(1, 3)
        else:
            _cyears_exp = rand.randint(2, 11)
            skill_count = rand.randint(3, 6)

        skills = rand.sample(SKILLS, k=skill_count)
        _craw_skills = make_messy(skills, rand)
        candidates.append(
            {
                "candidate_id": f"C{i:03d}",  # keep the i min of 3 width
                "city": rand.choice(CITIES),
                "years_exp": _cyears_exp,
                "raw_skills": _craw_skills,
                "resume_text": rand.choice(RESUME_TEMPLATES).format(
                    skills=", ".join(_craw_skills), years_exp=_cyears_exp
                ),
            }
        )

    # 2. Job postings
    for i in range(MAX_JOB_POSTINGS):
        _title = rand.choice(list(JOB_TITLE_N_REQUIREMENTS.keys()))
        _created_at = START_DATE + timedelta(
            seconds=rand.randint(0, int((END_DATE - START_DATE).total_seconds()))
        )
        job_postings.append(
            {
                "job_id": f"J{i:03d}",
                "title": _title,
                "required_skills": JOB_TITLE_N_REQUIREMENTS[_title]["required"],
                "preferred_skills": JOB_TITLE_N_REQUIREMENTS[_title]["preferred"],
                "created_at": _created_at.isoformat(),
            }
        )

    # 3. Application outcomes
    _applications = [
        (candidate, job) for candidate in candidates for job in job_postings
    ]

    _selected_applications = rand.sample(_applications, k=MAX_APPLICATION_OUTCOMES)

    for _candidate, _job in _selected_applications:
        _job_posted_at = datetime.fromisoformat(_job["created_at"])  # ty: ignore[invalid-argument-type]
        _applied_at = _job_posted_at + timedelta(
            seconds=rand.randint(1, int((END_DATE - _job_posted_at).total_seconds()))
        )

        application_outcomes.append(
            {
                "candidate_id": _candidate["candidate_id"],
                "job_id": _job["job_id"],
                "applied_at": _applied_at.isoformat(),
                "shortlisted": determine_shortlisting(_job, _candidate),
            }
        )

    return candidates, job_postings, application_outcomes


def main() -> None:
    candidates, job_postings, application_outcomes = generate_sample_data()

    # Ensures the data dir exits
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Write to jsonl files
    (DATA_DIR / "candidates.jsonl").write_text(
        "\n".join(json.dumps(item) for item in candidates) + "\n",
        encoding="utf-8",
    )

    (DATA_DIR / "jobs.jsonl").write_text(
        "\n".join(json.dumps(item) for item in job_postings) + "\n",
        encoding="utf-8",
    )

    (DATA_DIR / "applications.jsonl").write_text(
        "\n".join(json.dumps(item) for item in application_outcomes) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
