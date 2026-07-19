from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# All resume content lives here. Edit these values to update the site --
# the template renders directly from this data, no HTML editing required.
# ---------------------------------------------------------------------------

PROFILE = {
    "name": "Raj Aich",
    "role": "Computer Science / Cyber Security Student",
    "location": "Madhya Pradesh, India",
    "email": "rajaich594@gmail.com",
    "phone": "+91 9113346454",
    "linkedin_url": "https://linkedin.com/in/raj-aich-255a56387",
    "linkedin_label": "linkedin.com/in/raj-aich-255a56387",
    "mission": (
        "Motivated and detail-oriented student building a foundation in "
        "programming, systems, networking, and security — with hands-on "
        "practice in ethical hacking and vulnerability assessment."
    ),
    "photo": "img/profile.jpg",
}

ABOUT = (
    "I'm a <strong>Computer Science / Cyber Security</strong> student at Acropolis "
    "Institute (2024–2028), building a strong foundation across programming, "
    "operating systems, data structures, and computer networks. I'm especially "
    "drawn to the security side of the stack — <strong>ethical hacking</strong>, "
    "<strong>vulnerability assessment</strong>, and defensive techniques — and I "
    "like turning that theory into hands-on labs and academic projects that "
    "simulate real-world scenarios."
)

EDUCATION = {
    "degree": "Bachelor of Technology — Computer Science / Cyber Security",
    "school": "Acropolis Institute",
    "years": "2024 – 2028",
    "cgpa": "7.0",
}

SKILLS = [
    {
        "title": "Technical",
        "status": "loaded",
        "entries": [
            "C++", "Java", "Python", "SQL", "HTML / CSS", "Flask (basics)",
            "Data Structures & Algorithms", "Operating Systems", "DBMS",
            "Computer Networks",
        ],
    },
    {
        "title": "Cyber Security",
        "status": "active",
        "entries": [
            "Linux / Kali Linux", "Network Security Fundamentals",
            "Ethical Hacking Basics", "TryHackMe Labs",
            "Vulnerability Assessment", "Basic Web Security",
        ],
    },
    {
        "title": "Tools",
        "status": "ready",
        "entries": ["Git & GitHub", "VS Code", "MySQL", "Microsoft Office"],
    },
    {
        "title": "Languages",
        "status": "fluent",
        "entries": ["English — Fluent", "Hindi — Fluent", "Bengali — Proficient"],
    },
]

PROJECTS = [
    {
        "id": "001",
        "title": "Cyber Defender",
        "stack": "Cybersecurity Project",
        "points": [
            "Developed a cybersecurity-focused project demonstrating security concepts and defensive techniques.",
            "Applied networking and security fundamentals to simulate real-world cyber defense scenarios.",
        ],
    },
    {
        "id": "002",
        "title": "CPU Scheduling Simulator",
        "stack": "C++ Project",
        "points": [
            "Implemented FCFS, SJF, SRTF, and Round Robin CPU scheduling algorithms in C++.",
            "Calculated waiting time, turnaround time, and average performance metrics.",
        ],
    },
    {
        "id": "003",
        "title": "Operating System Laboratory",
        "stack": "Course Project",
        "points": [
            "Implemented memory management and process scheduling algorithms.",
            "Performed practical experiments on page replacement and CPU scheduling concepts.",
        ],
    },
]

CERTIFICATIONS = [
    "TryHackMe Cyber Security Learning Certificates",
    "Cyber Security Training Certificates",
]

STRENGTHS = [
    "Problem Solving", "Analytical Thinking", "Teamwork",
    "Communication", "Quick Learner", "Time Management",
]

INTERESTS = [
    "Cyber Security", "Ethical Hacking", "Software Development",
    "Programming", "Open-Source Learning", "Tech Research",
]


@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=PROFILE,
        about=ABOUT,
        education=EDUCATION,
        skills=SKILLS,
        projects=PROJECTS,
        certifications=CERTIFICATIONS,
        strengths=STRENGTHS,
        interests=INTERESTS,
    )


if __name__ == "__main__":
    # host=0.0.0.0 so it's reachable if you run this on a server/container
    app.run(host="0.0.0.0", port=5000, debug=True)
