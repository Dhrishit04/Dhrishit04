<!-- ========================= HEADER ========================= -->
<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&color=0:0D1117,50:0D2137,100:00D9FF&height=220&section=header&text=Dhrishit%20Seal&fontSize=64&fontColor=00D9FF&fontAlignY=38&animation=twinkling&desc=Full%20Stack%20%E2%80%A2%20DevOps%20%E2%80%A2%20Distributed%20Systems&descAlignY=60&descSize=18" />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&duration=3000&pause=800&color=00D9FF&center=true&vCenter=true&multiline=false&repeat=true&random=false&width=650&lines=Hey+there%2C+I'm+Dhrishit+Seal+%F0%9F%91%8B;MSc+CS+%40+University+College+Dublin+%F0%9F%87%AE%F0%9F%87%AA;Ex-SDE+Intern+%40+Nomura+%7C+Reliance;ModelPassport+%40+EXL+x+UCD+Hackathon+%F0%9F%8F%86;Backend+%2B+DevOps+%2B+AI+Agents;Spring+Boot+%7C+Microservices+%7C+Rust;SWE+%2F+SDE+Intern+%C2%B7+from+May+2027+%F0%9F%9A%80" alt="Typing SVG" />
</a>

<p>
  <img src="https://api.visitorbadge.io/api/visitors?path=https%3A%2F%2Fgithub.com%2FDhrishit04&label=PROFILE%20VIEWS&labelColor=%23555555&countColor=%2300D9FF&style=flat-square&labelStyle=upper" alt="Profile views" />
  <a href="https://www.builtbydhrishit.online/"><img src="https://img.shields.io/badge/PORTFOLIO-builtbydhrishit.online-00D9FF?style=flat-square&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <img src="https://img.shields.io/github/followers/Dhrishit04?label=FOLLOWERS&style=flat-square&color=A371F7&logo=github" />
  <img src="https://img.shields.io/badge/OPEN%20TO-SWE%20%2F%20SDE%20INTERNSHIPS%20%C2%B7%20MAY%202027%20%C2%B7%20REMOTE%20%7C%20ON--SITE%20DUBLIN%20%2F%20IRELAND-27C93F?style=flat-square&logo=rocket&logoColor=white" />
</p>

</div>

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 🧑‍💻 About Me

<div align="center">
  <picture><source media="(prefers-color-scheme: light)" srcset="./assets/terminal-light.svg" /><img src="./assets/terminal.svg" width="100%" alt="Animated terminal: whoami, education, experience, research, achievements, status" /></picture>
</div>

<details>
<summary><b>📜 Prefer it as code? Click to expand</b></summary>

```typescript
const dhrishit: Developer = {
  name:       "Dhrishit Seal",
  location:   "Dublin, Ireland 🇮🇪",
  education:  [
    { degree: "MSc Computer Science (Negotiated Learning)", school: "University College Dublin", period: "2026 – 2027" },
    { degree: "B.Tech CSE (Health Informatics)", school: "VIT Bhopal", period: "2022 – 2026", cgpa: 8.25 },
  ],
  interests:  ["Microservices", "Backend Systems", "DevOps", "AI Agents", "ML on Medical Imaging"],
  experience: ["SDE Intern @ Nomura Services India", "SDE Intern @ Reliance Industries"],
  published:  "IEEE Xplore — ViT vs CNN on OCT Scans",
  hackathons: ["ModelPassport — EXL x UCD Data & AI Hackathon 2026 (Finale)"],
  portfolio:  "https://www.builtbydhrishit.online",
  openTo:     { roles: ["SWE Intern", "SDE Intern"], from: "May 2027", mode: ["Remote", "On-site (Ireland, ideally Dublin)"] },
};
```

</details>

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 💼 Experience

**🏦 SDE Intern · Nomura Services India Pvt. Ltd.** · Mumbai &nbsp;`Aug 2025 – Jan 2026`
- Built a **Spring Boot** microservice (Apache POI, Java Streams) that fully automates an end-to-end Excel → DB financial data pipeline, replacing a 100% manual workflow; shipped via **Jenkins CI/CD** to the UAT batch server with **Autosys** scheduling and email integration
- Led backend development of the internal Budgeting application: RESTful API design, migrating a static menu to a DB-driven dynamic menu, and **RBAC** across UAT & DEV, covered by **JUnit & Mockito** suites
- Worked in target-driven Agile sprints, contributing to sprint planning and cutting issue resolution time

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/nomura-pipeline-light.svg" /><img src="./assets/nomura-pipeline.svg" width="100%" alt="Nomura pipeline: Autosys triggers a Spring Boot job that parses Excel and loads the database" /></picture>

**🏭 SDE Intern · Reliance Industries Limited** · Navi Mumbai &nbsp;`Oct 2024 – Jan 2025`
- Preprocessed and reconstructed controller output (OP) and process variable (PV) data to extract slow features using the **Dynamic Slow Feature Analysis (DSFA)** algorithm, improving signal precision and visualisation fidelity
- Validated noise robustness through numerical simulations on 18 months of process-control logs (**~390K samples** at 2-min intervals)
- Wrote a reusable Python script that runs daily (24h) on Jamnagar plant data streams, using DSFA + the **Hurst exponent** to detect and visualise valve stiction

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 🏆 Hackathons

<div align="center">
  <picture><source media="(prefers-color-scheme: light)" srcset="./assets/modelpassport-light.svg" /><img src="./assets/modelpassport.svg" width="100%" alt="ModelPassport pipeline: legacy model through five signed-off stages to a parity certificate" /></picture>
</div>

**ModelPassport** · *EXL x UCD Data & AI Hackathon 2026 (Finale)* &nbsp;`Nov 2026`
- Built an **agentic model-risk platform** that turns a legacy SAS / R / Python model into an evidence pack (inventory, cited documentation, Python rebuild, validation, monitoring) with **human sign-off at every gate**
- Owned the **`redev_engine`** service, which produces a **four-level parity certificate** against the legacy model's outputs

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 🚀 Featured Projects

<div align="center">

<!-- Repo cards (generated by scripts/profile_cards.py in .github/workflows/snake.yml) -->
<a href="https://github.com/Dhrishit04/Tournament-Tracker"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tournament-Tracker-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tournament-Tracker.svg" alt="Tournament-Tracker" /></picture></a>
<a href="https://github.com/Dhrishit04/Tesseract"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tesseract-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tesseract.svg" alt="Tesseract" /></picture></a>
<a href="https://github.com/Dhrishit04/Tournament_Tracker_Pro"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tournament_Tracker_Pro-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-Tournament_Tracker_Pro.svg" alt="Tournament_Tracker_Pro" /></picture></a>
<a href="https://github.com/Dhrishit04/HealthSim"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-HealthSim-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-HealthSim.svg" alt="HealthSim" /></picture></a>
<a href="https://github.com/Dhrishit04/MyFER"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-MyFER-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-MyFER.svg" alt="MyFER" /></picture></a>
<a href="https://github.com/Dhrishit04/My_Medisage"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-My_Medisage-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pin-My_Medisage.svg" alt="My_Medisage" /></picture></a>

</div>

<details open>
<summary><b>🏆 Tournament Tracker / Tournament Tracker Pro</b> — 200+ concurrent users, zero downtime</summary>

<br/>

[![Live site](https://img.shields.io/badge/LIVE-dongrefootballpremierleague.online-27C93F?style=flat-square&logo=vercel&logoColor=white)](https://dongrefootballpremierleague.online/)

> Full-stack tournament management platform deployed live with 200+ concurrent users and zero downtime.

- **Real-time sync** via Firestore snapshot listeners for live match updates & global broadcasts
- **Granular RBAC** with Firebase Auth + Firestore security rules across 3 admin tiers with full audit logging
- **Bulk ingestion** via Excel pipeline, season lifecycle management, responsive admin command center
- **Stack:** `Next.js` `React` `TypeScript` `Firestore` `Firebase Auth` `Tailwind CSS` `Framer Motion`

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/tournament-arch-light.svg" /><img src="./assets/tournament-arch.svg" width="100%" alt="Tournament Tracker architecture: admin writes pass RBAC into Firestore and fan out to live clients" /></picture>

</details>

<details open>
<summary><b>🧠 Tesseract</b> — cross-platform desktop AI agent</summary>

<br/>

- Desktop AI agent built with **Tauri, React and Rust**, with a native GUI that drives Python-based AI workflows for voice interaction, model-driven reasoning and task automation
- Modular **Python sidecar** with API-key-based LLM integration (OpenRouter), local speech processing, and automation tools for browser, desktop and document operations on Windows and macOS
- Agentic execution by bridging the frontend, native shell and Python services through **IPC and tool orchestration**
- **Stack:** `Tauri` `Rust` `React` `TypeScript` `Python` `OpenRouter`

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/tesseract-arch-light.svg" /><img src="./assets/tesseract-arch.svg" width="100%" alt="Tesseract architecture: voice request through React, Rust core and IPC to a Python sidecar" /></picture>

</details>

<details>
<summary><b>🏥 HealthSim</b> — software-based IoT health monitoring with dynamic risk assessment</summary>

<br/>

- Synthetic vital stream generation with `NumPy` / `Pandas`, ingested via a `Flask` REST API into `SQLite`
- `scikit-learn` driven risk analytics; visualised via `Recharts` / `Victory` on a React frontend
- **Stack:** `Python` `Flask` `React` `SQLite` `scikit-learn` `NumPy` `Pandas`

</details>

<details>
<summary><b>😶 MyFER</b> — real-time facial expression recognition</summary>

<br/>

- Deep-learning pipeline for live emotion detection from a webcam feed
- **Stack:** `Python` `OpenCV` `TensorFlow / Keras` `React`

</details>

<details>
<summary><b>💊 My Medisage</b> — patient & prescription workflow platform</summary>

<br/>

- **Stack:** `React` `Node.js` `Express` `MongoDB`

</details>

<details>
<summary><b>💸 Expense Tracker</b> — categorised spending analytics & trends</summary>

<br/>

- [Repository](https://github.com/Dhrishit04/Expense-Tracker) · **Stack:** `React` `Node.js` `Express` `MongoDB`

</details>

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 🧰 Tech Stack

<div align="center">

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/tech-marquee-light.svg" /><img src="./assets/tech-marquee.svg" width="100%" alt="Scrolling list of technologies" /></picture>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=2000&pause=500&color=A371F7&center=true&vCenter=true&width=500&height=30&lines=Languages+%E2%86%92+Backend+%E2%86%92+Databases+%E2%86%92+DevOps+%E2%86%92+Testing" />

<br/>

<b>Languages</b><br/>
<img src="https://skillicons.dev/icons?i=java,python,js,ts,rust,html,css&theme=dark" />

<b>Backend</b><br/>
<img src="https://skillicons.dev/icons?i=spring,nodejs,express,flask&theme=dark" />

<b>Frontend & Desktop</b><br/>
<img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,tauri&theme=dark" />

<b>Databases</b><br/>
<img src="https://skillicons.dev/icons?i=mysql,postgres,mongodb,firebase,sqlite&theme=dark" />
<img src="https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoft-sql-server&logoColor=white" height="48" />

<b>Data & ML</b><br/>
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" height="40" />

<b>DevOps & Tools</b><br/>
<img src="https://skillicons.dev/icons?i=git,gitlab,jenkins,docker,kubernetes,postman&theme=dark" />
<img src="https://img.shields.io/badge/SonarQube-4E9BCD?style=for-the-badge&logo=sonarqube&logoColor=white" height="48" />
<img src="https://img.shields.io/badge/Autosys-0B3D91?style=for-the-badge&logo=broadcom&logoColor=white" height="48" />
<img src="https://img.shields.io/badge/Jira-0052CC?style=for-the-badge&logo=jira&logoColor=white" height="48" />
<img src="https://img.shields.io/badge/Confluence-172B4D?style=for-the-badge&logo=confluence&logoColor=white" height="48" />

<b>Testing & Practices</b><br/>
<img src="https://img.shields.io/badge/JUnit5-25A162?style=for-the-badge&logo=junit5&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/Mockito-78A641?style=for-the-badge&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/CI%2FCD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/RBAC-A371F7?style=for-the-badge&logoColor=white" height="40" />
<img src="https://img.shields.io/badge/Agile%2FScrum-FF6B6B?style=for-the-badge&logoColor=white" height="40" />

</div>

## 📡 Currently Learning

<div align="center">

<img src="https://skillicons.dev/icons?i=kafka,rabbitmq,redis&theme=dark" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=15&duration=3500&pause=900&color=8B949E&center=true&vCenter=true&width=700&height=30&lines=event+streaming+with+Kafka;message+queuing+%26+routing+with+RabbitMQ;in-memory+caching+strategies+with+Redis;distributed+systems+design+%E2%80%94+one+partition+at+a+time" />

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/messaging-light.svg" /><img src="./assets/messaging.svg" width="100%" alt="Kafka partitions with consumer offsets compared with RabbitMQ exchange routing" /></picture>

</div>

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 📊 GitHub Analytics

<div align="center">

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/recent-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/recent.svg" width="100%" alt="Recently shipped: latest commits on public repos" /></picture>

<br/><br/>

<!-- Stats and language cards (generated by scripts/profile_cards.py) -->
<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/stats-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/stats.svg" height="180" alt="GitHub stats" /></picture>
<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/top-langs-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/top-langs.svg" height="180" alt="Most used languages" /></picture>
<img src="https://streak-stats.demolab.com/?user=Dhrishit04&theme=tokyonight&hide_border=true&background=0D1117&stroke=00D9FF&ring=00D9FF&fire=FF6B6B&currStreakLabel=00D9FF" height="180" />

<br/><br/>

<!-- Activity graph (generated by scripts/activity_graph.py in .github/workflows/snake.yml) -->
<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/activity-graph-light.svg" /><img width="100%" alt="Contribution activity, last 31 days" src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/activity-graph.svg" /></picture>

<br/><br/>

<!-- 3D contribution skyline (generated by .github/workflows/snake.yml) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/profile-night-rainbow.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/profile-gitblock.svg" />
  <img alt="3D contribution graph" src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/profile-night-rainbow.svg" width="100%" />
</picture>

<br/><br/>

<!-- Contribution snake (generated by .github/workflows/snake.yml) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/github-contribution-grid-snake.svg" />
  <img alt="github contribution grid snake animation" src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/github-contribution-grid-snake.svg" />
</picture>

<br/><br/>

<!-- Pac-Man (generated by scripts/pacman.py) -->
<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pacman-light.svg" /><img src="https://raw.githubusercontent.com/Dhrishit04/Dhrishit04/output/pacman.svg" alt="Pac-Man eating the contribution graph" /></picture>

</div>

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 📄 Publications & Certifications

- 📄 **IEEE Xplore** — [*A Comparative Study between Vision Transformers and CNN Models on Optical Computed Tomography Scans*](https://ieeexplore.ieee.org/document/11135526)
  — benchmarked ViT vs. CNN architectures for retinal disease detection (CNV, DME, Drusen) on OCT datasets
- 🎓 **UI/UX Fundamentals** — IIT Bombay
- 🎓 **HTML, CSS & JavaScript for Web Developers** — Johns Hopkins University
- 🎓 **Introduction to Relational Database and SQL** — Coursera

<picture><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" /><img src="./assets/divider.svg" width="100%" /></picture>

## 📬 Connect

<div align="center">

**🎯 Looking for SWE / SDE internships from May 2027, remote or on-site in Ireland (ideally Dublin). Let's talk!**

<a href="https://www.linkedin.com/in/dhrishit-seal-b5a959251"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
<a href="mailto:sealdhrishit@gmail.com"><img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white" /></a>
<a href="https://github.com/Dhrishit04"><img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" /></a>
<a href="https://www.builtbydhrishit.online/"><img src="https://img.shields.io/badge/Portfolio-00D9FF?style=for-the-badge&logo=googlechrome&logoColor=black" /></a>

<br/><br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=15&duration=4000&pause=1500&color=8B949E&center=true&vCenter=true&width=600&height=30&lines=%22First%2C+solve+the+problem.+Then%2C+write+the+code.%22+%E2%80%94+John+Johnson" />

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00D9FF,50:0D2137,100:0D1117&height=120&section=footer&animation=twinkling" />

</div>
