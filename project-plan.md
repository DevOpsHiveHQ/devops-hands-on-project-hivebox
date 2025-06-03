# 🐝 HiveBox DevOps Project Plan

## 🎯 Project Goal
Develop a RESTful API around openSenseMap data, optimized for beekeepers to monitor environmental data, built with scalable, containerized infrastructure and DevOps best practices.

---

## 🗺️ Project Phases

### Phase 1: Kickoff & Planning
- [x] Understand project goals and roles
- [x] Choose Agile methodology → **Kanban**
- [x] Create GitHub project board and fork repo
- [x] Pick 3 senseBox IDs:
  - Frauenkapellen `64103cc944c9f900078be488`
  - Humanoids BeBox `5eac732e712645001b432a26`
  - INDOOR AISLE SCHLIERN `5faee4be9b2df8001bacbdc7`
- [x] Define MVP mindset: "Make it work → Make it right → Make it fast"

---

## ⚙️ Tech Stack

- **Language:** Python / Node.js (optional)
- **API:** RESTful JSON
- **Data Source:** openSenseMap API
- **Containerization:** Docker
- **Orchestration (later):** Kubernetes
- **CI/CD:** GitHub Actions (later stages)
- **Monitoring (later):** Prometheus + Grafana
- **Docs:** Markdown-based in `/docs`

---

## 🔁 Workflow Rules

- 🔄 Work in branches, open Pull Requests (PR) for every phase.
- 📌 Don’t push directly to `main`.
- 🧾 Every feature/task must be documented in GitHub Issues.
- 📋 Use Kanban board for visual task tracking.
- 📝 Every phase update = commit + PR + doc update.

---

## ✅ Definition of Done (DoD)
- [ ] All required tasks for the phase implemented
- [ ] Code reviewed and merged via PR
- [ ] Documentation updated
- [ ] Manual/local test successful
- [ ] Phase issue closed

---

## 🧠 Notes & Ideas
- Later implement rate-limiting or caching for high-traffic.
- Possibly add frontend for beekeepers (e.g., Vue or Astro).
- Use `.env` to manage sensitive keys.
