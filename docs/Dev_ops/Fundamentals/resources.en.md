# Learning resources and certifications

Where to learn DevOps/Linux/Cloud cheaply or for free, and which certificates are recognized on the international market.

!!! warning "About prices"
    Prices change often (promotions, regional pricing, course changes). The amounts below are **approximate** and based on open sources from 2026; in some places the sources contradict each other. Always check the official page before paying.

## The learning path to certification

```mermaid
flowchart LR
    A[Linux<br>basics] --> B[Linux certificate<br>LFCS / RHCSA / LPIC-1]
    A --> C[Cloud basics<br>AWS CCP / AZ-900]
    C --> D[Cloud Associate<br>AWS SAA / AZ-104]
    B --> E[Containers<br>and Kubernetes]
    E --> F[KCNA]
    F --> G[CKA / CKAD]
    D --> H[IaC<br>Terraform Associate]
    G --> I[DevOps Pro<br>AWS DevOps / AZ-400 / CKS]
    H --> I
```

**Why this order:** first Linux and networking (which is exactly what our tasks cover), then cloud and containers, and finally automation and a specialization. A higher-level certificate builds on the knowledge below it.

## 1. Free practice and games

| Resource | What it teaches | Price | Note |
|---------|---------------|------|----------|
| [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) | Linux commands, SSH, files, networking, as a game | free | the best starting point after our Linux block; the other wargames (Leviathan, Natas...) are about security |
| [Linux Journey](https://linuxjourney.com/) | Linux from scratch | free | short lessons |
| [roadmap.sh DevOps](https://roadmap.sh/devops) | a complete DevOps map | free | useful for planning |
| [KillerCoda](https://killercoda.com/) | interactive Kubernetes, Docker and Linux labs in the browser | free (with limits) | CKA/CKAD practice |
| [Play with Docker](https://labs.play-with-docker.com/) | Docker in the browser | free | no installation |
| [SadServers](https://sadservers.com/) | fixing broken servers | free tier | troubleshooting skills |
| [GitLab University](https://university.gitlab.com/) | GitLab and CI/CD | free courses | for our CI/CD lectures |
| [Microsoft Learn](https://learn.microsoft.com/training/) | Azure, DevOps | free | for certificate preparation |
| [AWS Skill Builder](https://skillbuilder.aws/) | AWS | free basics + paid | preparing for Cloud Practitioner |
| [Google Cloud Skills Boost](https://www.cloudskillsboost.google/) | GCP | partly free | |
| [TryHackMe](https://tryhackme.com/) / [HTB Academy](https://academy.hackthebox.com/) | security, Linux, networking | free tier + subscription | for the security direction |

## 2. Paid courses: the economical choice

| Platform | What it is good for | Price (approximate) |
|-----------|-----------|-------------------|
| [KodeKloud](https://kodekloud.com/) | DevOps labs and courses, Kubernetes/Docker/Linux/Terraform practice in the browser; a simulator for the Kubernetes exams | an annual plan of about $250 (by 2026 sources; the price and promotions change often, so check the official page). Some courses are free |
| [Udemy](https://www.udemy.com/) | a specific topic, one-off | often $10–20 on sale; never buy at the full list price |
| [Coursera](https://www.coursera.org/) | structured programmes (Google, IBM, Meta, AWS) | subscription; often **financial aid** or a 7-day free trial |
| [freeCodeCamp](https://www.freecodecamp.org/) (YouTube) | long free courses (Docker, K8s, Linux, Terraform) | free |
| TechWorld with Nana, NetworkChuck (YouTube) | easy-to-follow DevOps videos | free |
| [Linux Foundation Training](https://training.linuxfoundation.org/) | official courses (the LFS101 Linux introduction is free on edX) | the introduction is free; full courses are paid |

**Recommendation for learning cheaply:** learn the theory from free resources + one paid lab platform (KodeKloud) for practice + one **exam** voucher. The exam is the most expensive part, so take it only once you are ready.

## 3. Certifications recognized on the market

### Linux

| Certificate | Issuer | Format | Price (approximate) |
|-------------|---------|---------|-------------------|
| **LFCS** (Linux Foundation Certified SysAdmin) | Linux Foundation | a practical exam in the terminal | about $395–445, with one free retake |
| **RHCSA** | Red Hat | a practical exam | expensive (about $400–500+, check officially) |
| **LPIC-1** | LPI | two multiple-choice exams | about $200 each |
| **CompTIA Linux+** | CompTIA | test + practical elements | about $370 |

**What I choose:** LFCS or RHCSA, because they are **practical** (a real terminal), which is closest to our VM tasks.

### Cloud

| Certificate | Level | Price (approximate) |
|-------------|------|-------------------|
| **AWS Cloud Practitioner** | entry | about $100 |
| **AWS Solutions Architect Associate** | intermediate, in very high demand | about $150 |
| **AWS DevOps Engineer Professional** | advanced | about $300 |
| **Azure AZ-900 / AZ-104 / AZ-400** | entry / administration / DevOps | AZ-900 about $99; prices vary by region |
| **Google Associate Cloud Engineer** | intermediate | about $125 |

### Kubernetes and containers

| Certificate | Format | Price (approximate) |
|-------------|---------|-------------------|
| **KCNA** | test, entry level | about $250 |
| **CKA** (Certified Kubernetes Administrator) | practical, in the terminal | about $395–445, including one free retake and the killer.sh simulator |
| **CKAD** (Application Developer) | practical | the same range |
| **CKS** (Security) | practical, CKA is a prerequisite | the same range |

### IaC, CI/CD, security

| Certificate | Issuer | Price (approximate) |
|-------------|---------|-------------------|
| **Terraform Associate** | HashiCorp | about $70 (the most affordable strong certificate) |
| **GitLab Certified CI/CD Associate** | GitLab | check officially; connects with our CI/CD lectures |
| **CompTIA Security+** | CompTIA | about $400; the basic security certificate |

## 4. Recommended plan (after our course)

| Stage | What | Approximate cost |
|-------|----|--------------------|
| 1 | Bandit (OverTheWire) + Linux Journey | $0 |
| 2 | our 27 tasks + the quizzes (on this site) | $0 |
| 3 | **Terraform Associate** (cheap, stands out on a CV) | about $70 |
| 4 | **AWS Cloud Practitioner** → **SAA** | about $100 → $150 |
| 5 | **KCNA** → **CKA** (KodeKloud labs + killer.sh) | about $250 → $395–445 |
| 6 | **LFCS** (practical proof of Linux skills) | about $395–445 |

**To save money:**

- Look for discount periods (the Linux Foundation often runs promotions during the year, especially on Black Friday and Cyber Monday).
- AWS and Microsoft often give out **free/discounted vouchers** at events and in their challenges.
- Prepare for one certificate at a time; taking many at once hurts your learning.
- Real practice (like our VM and tasks) is worth more for the exam than just watching videos.

## Sources

The approximate price data is taken from open reviews and they differ from each other, so treat them as a guide:
[CKA cost 2026](https://tutorsbot.com/blog/cka-certification-cost-2026),
[DevOps certifications 2026](https://devopscube.com/devops-certifications/),
[DevOps certification roadmap](https://www.examcert.app/blog/devops-certification-roadmap-2026/),
[KodeKloud pricing history](https://pricingsaas.com/companies/kodekloud).
For the exact price, use the issuer's official page.
