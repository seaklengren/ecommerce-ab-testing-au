# Strategic A/B Test Analysis: Optimising Checkout ROI
> **Business Impact:** Identified a 21.8% conversion lift, projecting an annualized revenue increase of **$220,000 AUD**.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Stats](https://img.shields.io/badge/Statistics-Hypothesis--Testing-green.svg)](https://en.wikipedia.org/wiki/Statistical_hypothesis_testing)
[![Insights](https://img.shields.io/badge/Insights-Actionable-orange.svg)](./docs/business_summary.md)

---

## 🔗 Project Navigation
[**📊 Business Summary: E-commerce A/B Testing Analysis**](./docs/business_summary.md) | [**🧪 Full Analysis Notebook**](./notebooks/ab_test_analysis.ipynb) | [**🖥️ Production Script**](./src/ab_test_analysis.py) | [**📈 Visual Report**](./visuals/)

---

## 🎯 Executive Summary
**The Problem:** High drop-off rate during the final checkout stage for an Australian e-commerce platform.
**The Solution:** A redesign of the checkout flow, transitioning from a 3-step friction-heavy model to a 1-step "Fast-Track" experience.
**The Result:** A statistically significant (**p=0.0003**) conversion increase, with the strongest performance seen in mobile users across **VIC** and **NSW**.

## 📊 Key Results at a Glance
| Metric | Baseline (Control) | New Flow (Treatment) | Impact (Lift) |
| :--- | :--- | :--- | :--- |
| **Conversion Rate** | 9.18% | 11.18% | **+21.8%** |
| **Revenue Per Session** | $9.91 AUD | $11.73 AUD | **+$1.82** |
| **Conf. Level** | -- | 95% | **Statistically Significant ✅** |

---

## 🧠 Business Insights (Why This Matters)
Hiring managers value the *why* more than the *how*:

*   **Mobile-First Strategy:** The Treatment saw an outsized benefit on Mobile devices. This validates the business case for **"Frictionless Mobile UX"** as a primary growth lever.
*   **Regional Performance:** **Victoria (VIC)** and **Queensland (QLD)** exhibited the highest lift. Recommendation: Pilot further regional-specific promotions in these high-response markets.
*   **Decision Confidence:** With a Z-statistic of 3.62, the probability that this uplift is due to random chance is **less than 0.05%**, providing the green light for a 100% site-wide rollout.

---

## 🛠️ Data Science Methodology
This project demonstrates an end-to-end analytical pipeline:
1.  **Exploration & EDA:** Segmented 12,000 sessions by 7 Australian states and 3 device types.
2.  **Inference:** Applied a **Two-Sample Z-Test for Proportions** to determine the significance of the conversion delta.
3.  **Revenue Modeling:** Quantified the fiscal uplift by calculating the delta in Average Revenue Per Session (ARPS).
4.  **Visual Storytelling:** Developed stakeholder-ready artifacts in `Seaborn` to explain complex shifts in user behavior.

---

## 📁 Architecture
```text
ecommerce-ab-testing-au/
├── src/          # Clean, modular, production-ready Python code
├── notebooks/    # Explanatory data science & EDA
├── visuals/      # Data-driven storytelling (PNGs)
├── docs/         # Strategic business summaries
└── data/         # Sampled AU session data
```
---
## 👤 Contact & Connect

**Seakleng Ren**  
*Data Analyst / Business Intelligence Specialist*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/seaklengren/)
[![Website](https://img.shields.io/badge/Portfolio-Visit_Site-green?style=flat&logo=googlechrome)](https://seaklengren.com/)
[![Email](https://img.shields.io/badge/Email-Contact_Me-red?style=flat&logo=gmail)](mailto:seakleng.ren7@gmail.com)

---