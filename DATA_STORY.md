# Swiggy Cuisine Performance Diagnostic — Executive Data Story

**Author**: Niveda  
**Target Audience**: Swiggy Category Management Team  

---

## Executive Summary

As Swiggy's category management team sets monthly revenue targets across key cuisine categories, keeping track of which cuisines are pulling their weight — and which specific restaurant partners are holding performance back — is vital for overall platform health. 

This diagnostic reviews monthly revenue performance across all six active platform cuisines (**North Indian**, **Chinese**, **South Indian**, **Fast Food**, **Desserts**, and **Italian**) during the **H1 2026 period (January to June 2026)**.

### Key Performance Highlights:
- **Total Platform Delivered Revenue**: **₹497,106** across **358 delivered orders**.
- **Overall Platform Average Order Value (AOV)**: **₹1,388.56**.
- **Performance Breakdown**:
  - **3 Cuisines Cleared Target**: North Indian, South Indian, and Italian.
  - **2 Cuisines Are on Watch List**: Chinese and Fast Food (within 15% of target).
  - **1 Cuisine Is in Critical Deficit**: Desserts (behind target by 21.22%).

---

## Performance Diagnostic Matrix

The table below breaks down H1 2026 performance against monthly category targets:

| Cuisine | H1 2026 Target (INR) | Actual Revenue (INR) | Variance (INR) | Percentage Variance | Delivered Orders | Average Order Value (INR) | Performance Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **North Indian** | ₹180,000 | ₹216,297 | -₹36,297 | **+20.17%** | 154 | ₹1,404.53 | **Above Target** |
| **South Indian** | ₹50,000 | ₹63,417 | -₹13,417 | **+26.83%** | 47 | ₹1,349.30 | **Above Target** |
| **Italian** | ₹10,000 | ₹14,735 | -₹4,735 | **+47.35%** | 11 | ₹1,339.55 | **Above Target** |
| **Chinese** | ₹140,000 | ₹127,840 | +₹12,160 | **-8.69%** | 91 | ₹1,404.84 | **Below Target - Watch** |
| **Fast Food** | ₹60,000 | ₹55,123 | +₹4,877 | **-8.13%** | 42 | ₹1,312.45 | **Below Target - Watch** |
| **Desserts** | ₹25,000 | ₹19,694 | +₹5,306 | **-21.22%** | 13 | ₹1,514.92 | **Below Target - Critical** |

---

## Detailed Performance Story & Analysis

### 1. High-Performing Category Anchors (Above Target)

- **North Indian**: This is the platform's heavy lifter. Generating **₹216,297** against an ambitious target of **₹180,000**, North Indian delivered a revenue surplus of **₹36,297 (+20.17%)** across 154 orders (43% of total platform order volume). Its success is backed by strong merchant anchors in major hubs, including `Tandoor Nights` (₹88,950), `Punjab Rasoi` (₹65,099), and `Spice Junction` (₹62,248) — all sitting firmly in the 'High' revenue tier.
- **South Indian**: Consistently popular, South Indian pulled in **₹63,417** against a target of **₹50,000**, generating a healthy surplus of **₹13,417 (+26.83%)** across 47 orders.
- **Italian**: While order count was modest (11 orders), Italian achieved the highest percentage surplus on the platform at **+47.35%** (bringing in **₹14,735** against a ₹10,000 target), powered by steady basket sizes averaging ₹1,339.55 per order.

### 2. Categories Needing Tactical Support (Below Target)

- **Chinese (Watch List)**: Chinese generated **₹127,840** against a target of **₹140,000**, leaving a gap of **₹12,160 (-8.69%)**. Demand is clearly strong — Chinese registered 91 delivered orders (2nd highest on Swiggy) with an AOV of ₹1,404.84. However, performance was pulled down by geographical gaps. While anchors like `Dragon Bowl` (₹59,364) and `Wok This Way` (₹58,955) performed well, `Sugar Rush` in Delhi recorded only 10 orders (₹9,521 total revenue), dragging down the regional category average.
- **Fast Food (Watch List)**: Brought in **₹55,123** against a target of **₹60,000**, resulting in a small shortfall of **₹4,877 (-8.13%)** across 42 orders.
- **Desserts (Critical Deficit)**: Desserts recorded the biggest shortfall, generating **₹19,694** against a **₹25,000** target — a **-21.22% deficit (-₹5,306)**. What makes this interesting is that Desserts has the **highest Average Order Value on the entire platform (₹1,514.92 per order)**. Customers who order desserts spend generously, but order volume was severely depressed (only 13 delivered orders in 6 months). Our SQL diagnostic revealed that `Sweet Tooth Bakery` in Bengaluru logged only 5 orders total across H1 2026 — the single quietest restaurant on the platform.

---

## Strategic Recommendations for the Category Team

1. **Targeted Merchant Onboarding for Chinese (Bridge the ₹12,160 Shortfall)**:  
   Chinese is already a high-volume consumer favorite (91 orders, ₹1,404.84 AOV). The shortfall isn't a lack of customer appetite — it's a supply-side gap in specific zones like Delhi where partner density is low. By onboarding 2 to 3 popular mid-tier Chinese restaurants in Delhi and Kolkata, Swiggy can easily capture existing search traffic and bridge the ₹12,160 shortfall to push Chinese past its target.

2. **Merchant Operational Audits & Meal-Pairing Prompts for Desserts (Address the 21.22% Deficit)**:  
   Desserts commands the platform's highest basket size (₹1,514.92), but suffers from extremely low order frequency. The category team should run an operational check on `Sweet Tooth Bakery` and `Choco Delight` (checking menu availability, operating hours, and visibility). Simultaneously, Swiggy should introduce automated checkout prompts suggesting dessert add-ons when users place North Indian or Chinese meal orders, converting high AOV potential into frequent orders.
