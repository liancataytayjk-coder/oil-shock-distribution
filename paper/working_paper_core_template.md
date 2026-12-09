---
title: "Who Pays for Oil Shocks? Fuel Price Pass-Through to the Prices of Low-Income Households across Philippine Regions"
subtitle: "{{ subtitle }}"
author:
  - "{{ author }}[^aff]"
date: "{{ date }}"
abstract: |
  This paper asks three questions. How much do retail fuel prices raise the prices that Filipino households pay? Do low-income households, the poorest 30% by income per person, pay more than all households, and by how much? Does the answer depend on the region? It uses the monthly consumer price indices of the Philippine Statistics Authority for all households and for low-income households in 17 regions, January 2001 to August 2026, and estimates panel local projections, the method of Kpodar and Liu (2022). A 1% rise in retail fuel prices raises the price level of all households by {{ pn.p_all_c0 }}% within the month and by {{ pn.p_all_c12 }}% after a year. The price level of low-income households rises about {{ pn.gap_rel_pct }}% more: {{ pn.gap_c6|replace("−", "") }} percentage points more after six months. Budget shares alone predict the opposite, so the difference comes from price increases within spending categories, mainly food. The response differs significantly across regions, but not with regional poverty or food shares. The results hold with the world crude price as the shock and without any single region.

  **Keywords:** oil price shocks; inflation inequality; fuel prices; local projections; Philippines

  **JEL classification:** E31, Q41, I32, D31
bibliography: references.bib
link-citations: true
---

<#-- Core working paper (chapter form). Same scope and numbers as paper/manuscript (decisions D16-D17).
     Rendered by code/python/13_core_package.py. pn = panel_numbers.json, n = paper_numbers.json,
     x = computed in 11_manuscript.py / 13_core_package.py, t = tables. --#>

[^aff]: {{ affiliation }}.

# Chapter 1. Introduction

## 1.1 Background of the study

The Philippines imports almost all of the oil it uses. When world oil prices rise, households feel it quickly: at the pump, in jeepney and bus fares, in the price of liquefied petroleum gas (LPG) for cooking, and, after a few months, in the price of food, which must be grown, milled and trucked. Since 2000 the country has gone through several oil price surges: the run-up of 2004–2006, the spike of 2008 that coincided with the world rice crisis, the surge of 2021–2022 after the pandemic, and the shock of 2026. In April 2026 the retail fuel price index was {{ n.yoy_fuel_apr }}% higher than a year earlier, and inflation for low-income households reached {{ n.yoy_b30_apr }}%, against {{ n.yoy_all_apr }}% for all households.

Governments respond to such shocks with fuel tax relief, fuel subsidies and cash transfers. Each response assumes an answer to a simple question: who pays more when fuel prices rise? If richer households pay more, broad fuel tax relief mostly helps them. If poorer households pay more, relief should be aimed at them, and at the goods through which they pay.

## 1.2 Statement of the problem

The largest study of the question, by @kpodar_liu_2022, covers 122 countries and finds that fuel price increases are *progressive*: they raise the cost of living of richer households more than that of poorer households. Their price index for each income group, however, gives every group the same price change within a spending category, such as food, and lets only the groups' spending shares differ. If poorer households buy different goods within a category, and those goods respond differently to fuel prices, that design cannot see it.

The Philippines allows a direct test. The Philippine Statistics Authority (PSA) publishes every month, for each region, a consumer price index for low-income households that uses their own spending pattern, item by item, next to the headline index for all households. This study uses the two indices to answer three research questions.

1. **Pass-through.** How much, and how fast, do retail fuel prices raise the price level of all households and of low-income households?
2. **Who pays more, and by how much?** Does the price level of low-income households rise more or less than that of all households, by how much, and can differences in spending shares explain it?
3. **Geography.** Does the response differ across the 17 regions, and do the differences follow regional poverty or food spending?

## 1.3 Objectives of the study

The general objective is to measure how retail fuel price shocks are shared between low-income households and all households in the Philippine regions. The specific objectives are (1) to describe the inflation of the two groups and the fuel price shocks of 2001–2026; (2) to estimate the cumulative response of each group's price level to a 1% rise in retail fuel prices; (3) to estimate the gap between the two responses and compare it with the gap implied by spending shares alone; (4) to estimate a separate response for each region and test whether the regions respond equally; and (5) to check the results with the world crude price as the shock and without each region in turn.

## 1.4 Significance of the study

To the author's knowledge, this is the first study to estimate fuel price pass-through with an official price index for low-income households. The results matter for three groups of readers. For the Department of Finance and Congress, they show whether fuel tax relief reaches low-income households. For the Department of Social Welfare and Development, they show how large a fuel-related top-up to cash transfers should be, and where. For the Bangko Sentral ng Pilipinas, they show how fast and how far fuel prices move consumer prices, and for whom.

## 1.5 Scope and limitations

The study covers 17 regions on the map used before the Negros Island Region was created in 2024, monthly, with shock dates from January 2001 to August 2026. It compares the poorest 30% of households with all households, not with the richest; this understates the difference between the poorest and the richest. The low-income series before 2018 are back-calculated by the PSA. The study measures the effect of retail fuel prices; it does not separate why world oil prices moved. The budget-share calculation of Chapter 4 is descriptive: it shows where the gap comes from but does not test a causal channel.

## 1.6 Definition of terms

*Consumer price index (CPI)*: the cost of a fixed basket of goods and services in a month, relative to its cost in a base year (here 2018 = 100). *Headline index*: the CPI of all households. *Low-income index*: the CPI of the 30% of households with the lowest income per person, weighted with their own spending pattern. *Inflation*: the percentage change of a price index; in this study, monthly, measured as 100 times the change in its natural logarithm. *Retail fuel price* (or *pump price*): the price consumers pay for gasoline and diesel at filling stations, including taxes and dealer margins. *World crude price*: the price of unrefined oil traded internationally. *Budget share*: the percentage of a group's spending that goes to a good. *Fuel cost share*: the share of a good's production and distribution cost that is spent on fuel. *Pass-through*: the percentage change in a price level caused by a 1% change in fuel prices. *Inflation gap*: headline inflation minus low-income inflation; negative when low-income households' prices rise more. *Regressive* and *progressive*: an effect that falls more heavily on poorer and on richer households, respectively. Each term is defined again, with a formula, where it is first used in Chapter 3.

# Chapter 2. Review of related literature

The literature that bears on the three research questions falls into three groups: how fuel prices pass through to consumer prices, how oil prices affect Philippine inflation, and who bears price changes. Table 1 summarises the six studies this paper builds on.

**Fuel prices and the cost of living by income group.** The study closest to this one is @kpodar_liu_2022. Using monthly retail fuel prices and consumer price indices for 122 countries over 2000–2019, they build a price index for each income fifth by combining the published price changes of the main spending categories with each fifth's spending shares from household surveys. They then estimate local projections of each index on retail fuel price changes. A 1% rise in retail fuel prices raises inflation by about {{ n.kl_adv_b0 }} percentage points on impact in advanced economies and {{ n.kl_dev_b0 }} in developing economies; crude oil prices understate this effect; and the effect is progressive. Their design implies that broad fuel tax relief benefits richer households most. For the question of this paper, its limitation is that all income groups share the same price change within each category.

**How oil prices reach consumers.** @kpodar_abdallah_2017 assemble monthly retail gasoline prices for 162 countries and estimate how changes in world crude prices pass through to pump prices. Pass-through peaks after about six months and is larger for price increases than for decreases, so retail prices, not crude prices, measure the shock that consumers face. @choi_etal_2018 estimate, for 72 economies over 1970–2015, that a 10% rise in world oil prices raises domestic inflation by about 0.4 percentage points on impact, an effect that fades within two years; the share of transport in the basket and energy subsidies explain most differences across countries. Neither study distinguishes income groups.

**Oil prices and Philippine inflation.** @allon_pineda_etal_2026 estimate local projections of Philippine headline and core inflation and of inflation expectations on world oil, world food and domestic rice price shocks. Oil and food shocks have significant and lasting effects, and the second-round effects of oil, through the prices of other goods, are larger than its direct effects. The study does not ask which households bear the increase.

**Who bears price changes.** @dorband_etal_2019 combine household surveys of 87 low- and middle-income countries with input–output tables and find that carbon pricing is progressive in countries with incomes below about USD 15,000 per person, because energy spending shares first rise and then fall with income. @jaravel_2021 reviews the evidence on *inflation inequality*, the difference in inflation rates across income groups, and shows that aggregating goods into broad categories hides much of it. For the Philippines, @fujii_2013 finds that the food price increases of 2006–2008 raised poverty, with the poorest households hit hardest.

**Synthesis and gap.** The cross-country evidence says that fuel price shocks are progressive, but it rests on spending shares, and the inflation-inequality literature warns that spending shares can hide differences within categories. No study has estimated fuel price pass-through with an official price index for low-income households, or asked whether the answer differs across regions of one country. This paper fills that gap with the method of @kpodar_liu_2022 and the PSA's regional low-income indices.

Table: Table 1. Summary of the studies reviewed

| Study | Data | Method | Main finding | Use in this study |
|-----------------------|----------------------------|--------------------|----------------------------------|------------------------|
| @kpodar_liu_2022 | 122 countries, 2000–2019, monthly | Local projections; spending-share index by income fifth | Fuel shocks raise prices; effect progressive | Model and specification |
| @kpodar_abdallah_2017 | 162 countries, retail gasoline prices | Local projections | Crude-to-pump pass-through peaks at six months | Retail price as the shock |
| @choi_etal_2018 | 72 economies, 1970–2015 | Local projections | 10% oil rise adds 0.4 pp to inflation on impact | Size of the effect |
| @allon_pineda_etal_2026 | Philippines, national, monthly | Local projections | Oil and food shocks lasting; second-round effects large | Philippine benchmark |
| @dorband_etal_2019 | 87 countries, household surveys | Input–output incidence | Energy pricing progressive in poorer countries | Spending-share view |
| @jaravel_2021 | Review; United States price data | Review | Broad categories hide inflation inequality | Within-category view |

# Chapter 3. Framework and methodology

## 3.1 Conceptual framework

Fuel is an input to almost every good. A fuel price shock reaches households in two ways (Figure 1). The *direct* channel is the fuel households buy themselves, for their own vehicles. The *indirect* channel is every other good whose production or distribution uses fuel: fares, food, utilities and restaurant meals. Following the input–output price model [@miller_blair_2009], two shares decide how much each household group pays.

The *budget share* of good *k* for group *g* is the percentage of the group's spending that goes to that good:

$$w^g_k = 100 \times \frac{E^g_k}{\sum_{j} E^g_j}, \qquad\qquad (1)$$

where $E^g_k$ is the total spending of households in group *g* on good *k*, the sum in the denominator runs over all goods *j*, *g* = *A* denotes all households and *g* = *L* low-income households. For example, food takes {{ n.w_food_b30 }}% of the budget of low-income households and {{ n.w_food_all }}% of the budget of all households.

The *fuel cost share* of good *k* is the share of its production and distribution cost spent on fuel, directly and through its inputs. If margins and other costs do not change, a fuel price shock raises the price of good *k* in proportion to it:

$$\pi_{k,t} \approx \phi_k\, f_t, \qquad\qquad (2)$$

where $\pi_{k,t}$ is the percentage change in the price of good *k* in month *t*, $\phi_k$ is its fuel cost share (between 0 and 1) and $f_t$ is the percentage change in the retail fuel price. For example, if fuel made up 30% of the cost of a bus ride, a 10% rise in fuel prices would raise the fare by about 3%.

A group's inflation is the budget-share-weighted average of the price changes of the goods it buys:

$$\pi^g_t \approx \sum_k \frac{w^g_k}{100}\, \pi_{k,t} \approx \Phi^g f_t, \qquad \Phi^g = \sum_k \frac{w^g_k}{100}\, \phi_k, \qquad\qquad (3)$$

where $\pi^g_t$ is the inflation rate of group *g* and $\Phi^g$ is the *fuel intensity* of the group's basket, the budget-share-weighted average of the fuel cost shares. A group's prices respond more to fuel the more of its budget goes to fuel-intensive goods.

The two groups are compared with the *inflation gap*:

$$\Delta D_t = \pi^A_t - \pi^L_t, \qquad\qquad (4)$$

where $\pi^A_t$ and $\pi^L_t$ are the inflation rates of all households and of low-income households in month *t*. A negative gap means that low-income households' prices rose more: a *regressive* effect. A positive gap is *progressive*. The gap splits exactly into two parts:

$$\pi^A_t - \pi^L_t = \underbrace{\sum_k \frac{w^A_k - w^L_k}{100}\, \pi^A_{k,t}}_{\text{weights effect}} + \underbrace{\sum_k \frac{w^L_k}{100}\, (\pi^A_{k,t} - \pi^L_{k,t})}_{\text{within-category effect}}, \qquad\qquad (5)$$

where *k* indexes spending categories and $\pi^A_{k,t}$ and $\pi^L_{k,t}$ are the price changes of category *k* in each group's index. The *weights effect* arises because the groups divide their budgets differently across categories. The *within-category effect* arises because the groups buy different goods within a category, for example ordinary rice rather than meat. The cross-country measure of @kpodar_liu_2022 captures only the weights effect; the PSA's low-income index captures both.

![Figure 1. Conceptual framework: a retail fuel price shock reaches the price levels of all households and of low-income households through direct and indirect channels; the inflation gap is the difference between them.](../output/figures/figW1_framework.png){width=92%}

## 3.2 Data

Table 2 lists the variables. All price data are monthly consumer price indices of the PSA on the 2018 = 100 base [@psa_openstat_2026], for each of 17 regions. The *retail fuel price* is measured with the CPI sub-index 07.2.2, "fuels and lubricants for personal transport", whose monthly changes correlate at 0.87 with the World Bank's Manila pump price over 2016–2025. The *world crude price* is the Dubai benchmark, the reference price for crude oil imported into Asia [@worldbank_cmo_2026], converted to pesos with the monthly exchange rate.

The low-income series join the PSA's own back-calculated series for 2000–2017 to the current series, in January 2012 and January 2018.[^splice] The back-calculations exist only for the 17-region map used before the Negros Island Region was created in 2024, so the study keeps that map and extends it to August 2026 with the monthly changes published on the new map.[^nir] The panel is balanced: 17 regions, 392 months from January 1994 to August 2026. The estimation sample uses shock dates from January 2001 to August 2026, which gives {{ pn.obs_h0 }} region-months. The budget-share calculation uses the 2018 budget shares of the two groups and the national price indices of the 13 spending categories.

[^splice]: Monthly changes in the gap are larger in those two months than on average; adding indicator variables for them leaves the national estimate of the gap unchanged to three decimals.

[^nir]: The new map changes the boundaries of Regions VI, VII and XII and of the Bangsamoro region. Dropping their re-mapped 2026 months leaves the six-month gap unchanged to three decimals.

Table: Table 2. Variables and sources

| Variable | Definition | Source |
|----------------------------|------------------------------------------------------|----------------------|
| Fuel shock, $f_{r,t}$ | 100 × monthly change in ln of the retail fuel price index (CPI 07.2.2), region *r* | PSA |
| Headline inflation, $\pi^A_{r,t}$ | 100 × monthly change in ln of the CPI of all households | PSA |
| Low-income inflation, $\pi^L_{r,t}$ | 100 × monthly change in ln of the CPI of the bottom 30% | PSA |
| Inflation gap, $\Delta D_{r,t}$ | $\pi^A_{r,t} - \pi^L_{r,t}$ | Computed |
| World crude price shock | 100 × monthly change in ln of Dubai crude in pesos | World Bank; BSP |
| Category price changes | 100 × monthly change in ln of the national CPI of 13 categories | PSA |
| Budget shares, $w^A_k$, $w^L_k$ | 2018 CPI weights of the 13 categories, by group | PSA |
| Poverty rate; food share | 2018 poverty incidence; food share of the regional basket | PSA |

## 3.3 Method: from the distributed-lag model to local projections

The method is built in seven steps, starting from a model that most readers know.

**Step 1: the variables.** All variables are monthly percentage changes, measured as 100 times the change in the natural logarithm:

$$f_{r,t} = 100\,(\ln F_{r,t} - \ln F_{r,t-1}), \qquad \pi^g_{r,t} = 100\,(\ln P^g_{r,t} - \ln P^g_{r,t-1}), \qquad\qquad (6)$$

where *r* indexes the 17 regions, *t* indexes months, $F_{r,t}$ is the retail fuel price index of region *r* in month *t*, $P^g_{r,t}$ is the price index of group *g* and ln is the natural logarithm. For example, the national fuel index rose from {{ x.fuel_feb26 }} in February 2026 to {{ x.fuel_mar26 }} in March, a fuel shock of $100 \ln({{ x.fuel_mar26 }}/{{ x.fuel_feb26 }}) \approx {{ x.f_mar26 }}$%. The gap of equation (4) becomes $\Delta D_{r,t} = \pi^A_{r,t} - \pi^L_{r,t}$.

**Step 2: the starting point.** For a single price series, an autoregressive distributed-lag (ARDL) model of inflation is

$$\pi_t = \alpha + \sum_{q=1}^{p} \varphi_q\, \pi_{t-q} + \sum_{q=0}^{p} \theta_q\, f_{t-q} + \varepsilon_t, \qquad\qquad (7)$$

where $\pi_t$ is inflation in month *t*, $f_{t-q}$ is the fuel shock *q* months earlier, *p* is the number of lags (*p* = 12), $\alpha$ is a constant, $\varphi_q$ and $\theta_q$ are coefficients, and $\varepsilon_t$ is the error term. The effect of a one-time 1% fuel shock on inflation *h* months later, the *dynamic multiplier* $m_h$, is built up recursively:

$$m_0 = \theta_0, \qquad m_h = \theta_h + \sum_{q=1}^{\min(h,p)} \varphi_q\, m_{h-q} \quad (h \geq 1), \qquad\qquad (8)$$

where $\theta_h = 0$ for *h* > *p*. Each multiplier depends on every coefficient of equation (7), so an error in an early coefficient carries over to all later horizons.

**Step 3: the local projection.** @jorda_2005 proposed estimating each multiplier directly: keep the right-hand side of equation (7), but move the left-hand side *h* months ahead,

$$\pi_{t+h} = \alpha_h + \beta_h\, f_t + \sum_{q=1}^{p} \gamma_{q,h}\, \pi_{t-q} + \sum_{q=1}^{p} \lambda_{q,h}\, f_{t-q} + u_{t+h}, \qquad\qquad (9)$$

where $\pi_{t+h}$ is inflation *h* months after month *t*, $\beta_h$ is the response at horizon *h* to a 1% fuel shock in month *t*, $\gamma_{q,h}$ and $\lambda_{q,h}$ are coefficients on past inflation and past fuel shocks, $\alpha_h$ is a constant and $u_{t+h}$ is the error term. A local projection is thus an ARDL regression whose dependent variable has been shifted *h* months into the future. It is estimated by ordinary least squares once for each *h* = 0, 1, …, 12. With enough lags, the two approaches estimate the same response [@plagborg_wolf_2021].

**Step 4: from inflation to the price level.** Policy questions concern the price level: how much higher are prices *h* months after the shock? The sum of inflation from month *t* to month *t + h* is the percentage change in the price level over that period, so

$$\sum_{j=0}^{h} \pi_{t+j} = \alpha_h + B_h\, f_t + \sum_{q=1}^{p} \gamma_{q,h}\, \pi_{t-q} + \sum_{q=1}^{p} \lambda_{q,h}\, f_{t-q} + u_{t+h}, \qquad\qquad (10)$$

where $\sum_{j=0}^{h} \pi_{t+j} = 100\,(\ln P_{t+h} - \ln P_{t-1})$ and $B_h$, the *cumulative response*, is the percentage change in the price level caused by a 1% fuel shock. For example, $B_{12} = 0.10$ means that a 10% rise in fuel prices makes the price level 1.0% higher a year later.

**Step 5: holding later shocks constant.** Fuel price increases tend to come in runs. Without further controls, $B_h$ would credit the first shock with the effect of the shocks that follow it. Following @teulings_zubanov_2014 and @kpodar_liu_2022, the fuel shocks between month *t* and month *t + h* are added, with a linear trend:

$$\sum_{j=0}^{h} \pi_{t+j} = \alpha_h + B_h\, f_t + \sum_{q=1}^{p} \gamma_{q,h}\, \pi_{t-q} + \sum_{q=1}^{p} \lambda_{q,h}\, f_{t-q} + \sum_{l=1}^{h-1} \rho_{l,h}\, f_{t+l} + \delta_h\, t + u_{t+h}, \qquad\qquad (11)$$

where $f_{t+l}$ is the fuel shock *l* months after month *t* (a *lead*), $\rho_{l,h}$ is its coefficient and *t* is a linear time trend with coefficient $\delta_h$.

**Step 6: the regional panel.** Equation (11) is estimated on all 17 regions together, with each region's own inflation and fuel shock and a separate constant for each region:

$$\sum_{j=0}^{h} y_{r,t+j} = \mu_{r,h} + B_h\, f_{r,t} + \sum_{q=1}^{12} \gamma_{q,h}\, y_{r,t-q} + \sum_{q=1}^{12} \lambda_{q,h}\, f_{r,t-q} + \sum_{l=1}^{h-1} \rho_{l,h}\, f_{r,t+l} + \delta_h\, t + u_{r,t+h}, \qquad\qquad (12)$$

where $y_{r,t}$ is the outcome of region *r* in month *t* (headline inflation, low-income inflation, or the gap), $f_{r,t}$ is the region's fuel shock and $\mu_{r,h}$ is a *region fixed effect*, a constant for each region that absorbs everything about the region that does not change over time, such as its distance from Manila or its typical diet. Lags and leads are taken within each region.

**Step 7: standard errors.** The outcome at horizon *h* overlaps with those of neighbouring months, and all regions are hit by the same national events in the same month, so the errors are correlated over time and across regions. *Driscoll–Kraay standard errors* with *h* + 1 lags allow for both [@driscoll_kraay_1998]. The study reports 90% confidence bands, $B_h \pm 1.645 \times \text{s.e.}(B_h)$, as in the reference study; a band that excludes zero indicates a response significant at the 10% level.

## 3.4 Method: does geography matter?

To estimate a separate response for each region while keeping the dynamics common, $B_h f_{r,t}$ in equation (12) is replaced with a set of interactions:

$$B_h\, f_{r,t} \;\longrightarrow\; \sum_{s=1}^{17} B_{h,s}\, \big(f_{r,t} \times \mathbb{1}[r = s]\big), \qquad\qquad (13)$$

where *s* indexes regions, $\mathbb{1}[r = s]$ equals one for the observations of region *s* and zero otherwise, and $B_{h,s}$ is the response of region *s*. Whether all regions respond equally, $B_{h,1} = \dots = B_{h,17}$, is tested with the Wald statistic

$$W_h = (R\hat{b}_h)'\,(R\hat{V}_h R')^{-1}\,(R\hat{b}_h), \qquad\qquad (14)$$

where $\hat{b}_h$ is the vector of the 17 estimated responses, $\hat{V}_h$ is its Driscoll–Kraay covariance matrix and *R* is the 16 × 17 matrix whose rows take the difference between each of the first 16 responses and the 17th. Under equal responses, $W_h$ follows a chi-squared distribution with 16 degrees of freedom. The regional responses are then correlated with each region's poverty rate and food budget share.

## 3.5 Method: the budget-share calculation

To ask whether spending shares can explain the gap, the weights effect of equation (5) is applied to estimated responses. Equation (11) is estimated for each of the 13 categories of the national headline index, and

$$G^{w}_{12} = \sum_{k=1}^{13} B^{(k)}_{12}\, \frac{w^A_k - w^L_k}{100}, \qquad\qquad (15)$$

where $B^{(k)}_{12}$ is the twelve-month response of category *k* to a 1% fuel shock (Newey–West standard errors), $w^A_k$ and $w^L_k$ are the 2018 budget shares, and $G^{w}_{12}$ is the gap that would arise if both groups faced the same price change within each category. The difference between the estimated gap and $G^{w}_{12}$ is the within-category part. This is an accounting exercise: it describes the source of the gap and does not test a causal channel.

## 3.6 Robustness checks and software

Two checks address the main threats to the results. First, the retail fuel price is set at home and could respond to domestic conditions; replacing it with the world crude price in pesos, which is set in world markets, tests whether the result depends on that. Second, one region could drive the pooled result; the gap is re-estimated 17 times, leaving out one region each time. The estimates are computed in Python (`linearmodels`) and reproduced in Stata 17 (`xtscc`); the do-files and data accompany this paper.

# Chapter 4. Results and discussion

## 4.1 Descriptive analysis

Table 3 summarises the four variables of the panel. Fuel prices are far more volatile than consumer prices: the monthly fuel shock has a standard deviation of {{ w.sd_fuel }} percent, against {{ w.sd_all }} for headline inflation. Low-income inflation averaged {{ w.mean_b30 }}% a month, above the {{ w.mean_all }}% of all households, so the average gap is negative ({{ w.mean_gap }} points a month). The difference is larger in 2001–2012 than in 2013–2026.

Table: Table 3. Summary statistics, 17-region panel, monthly, January 2001 to August 2026

{{ w.summary }}

::: {custom-style="Table Note"}
*Notes:* All variables are 100 × the monthly change in the natural logarithm (gap: percentage points). Region-months: {{ w.n_obs }}.
:::

Low-income inflation exceeded headline inflation in {{ n.d_years_b30_higher }} of the {{ n.d_years_total }} years from 2001 to 2025 (Figure 2). The largest difference occurred in 2008, when the oil price spike coincided with the rice price crisis: annual inflation reached {{ n.d_2008_b30 }}% for low-income households against {{ n.d_2008_all }}% for all households. The regressions below ask how much of such differences fuel prices cause.

![Figure 2. Year-on-year inflation of all households and of low-income households ("bottom 30%") (a), the difference between them (b), and the retail fuel price index (c), Philippines, 2001–2026.](../output/figures/fig03_trends.png){width=85%}

## 4.2 Pass-through to all households and low-income households

Retail fuel prices pass through quickly and lastingly to both groups (Table 4, Figure 3). A 1% rise raises the price level of all households by {{ pn.p_all_c0 }}% in the month of the shock, by {{ pn.p_all_c6 }}% after six months and by {{ pn.p_all_c12 }}% after a year; a 10% rise in pump prices thus leaves prices about {{ pn.p_all_c12_10pct }}% higher a year later. The price level of low-income households rises by {{ pn.p_b30_c0 }}%, {{ pn.p_b30_c6 }}% and {{ pn.p_b30_c12 }}%. The two groups respond almost equally in the first month, and the low-income response pulls ahead from the third month. About half of the one-year effect arrives in the month of the shock. The impact response for all households is the same size as the advanced-economy estimate of @kpodar_liu_2022 ({{ n.kl_adv_b0 }}).

Table: Table 4. Cumulative response of the price level to a 1% rise in retail fuel prices, 17-region panel

{{ t.responses }}

::: {custom-style="Table Note"}
*Notes:* Percentage change in the price level (gap: percentage points) *h* months after the shock; equation (12), region fixed effects; Driscoll–Kraay standard errors in parentheses. \* *p* < 0.10, \*\* *p* < 0.05, \*\*\* *p* < 0.01.
:::

![Figure 3. Cumulative response of the price level of all households and of low-income households to a 1% rise in retail fuel prices, with 90% bands.](../output/figures/figP1_passthrough.png){width=70%}

## 4.3 Who pays more, and by how much?

Low-income households pay more. The gap responds negatively at every horizon, and its 90% band excludes zero from {{ pn.gap_sig_from }} to {{ pn.gap_sig_to }} months (Table 4, Figure 4). Six months after a 1% rise in fuel prices, the price level of low-income households has risen {{ pn.gap_c6|replace("−", "") }} percentage points more than that of all households (standard error {{ pn.gap_c6_se }}); after a year the difference is {{ pn.gap_c12|replace("−", "") }} points ({{ pn.gap_c12_se }}). Relative to the response of all households, the low-income price level rises about {{ pn.gap_rel_pct }}% more. In concrete terms, a 10% rise in pump prices raises the price level of all households by {{ pn.all6_10pct }}% after six months, and that of low-income households by about {{ pn.gap6_10pct }} percentage points more. The progressive effect found across countries does not hold in the Philippines.

![Figure 4. Cumulative response of the gap 100 × ln(headline index / low-income index) to a 1% rise in retail fuel prices, with 90% band. Values below zero mean that low-income households' prices rise more.](../output/figures/figP2_gap.png){width=70%}

Spending shares point the other way (Table 5). If both groups faced the same price change within each category, equation (15) gives a twelve-month gap of {{ n.gap_weights_only }}, a progressive effect. Food pushes the gap toward regressive ({{ n.dec_food }}), because low-income households spend {{ n.w_food_b30 }}% of their budget on it against {{ n.w_food_all }}%. Housing and utilities ({{ n.dec_housing }}) and transport ({{ n.dec_transport }}) push it the other way, because all households spend more on them and transport prices respond most to fuel ({{ n.div_transport }} after a year). The estimated gap after twelve months is {{ pn.gap_c12 }}, so the within-category part is about {{ n.within12_pan }}. Prices rise faster *within* the categories that low-income households buy. The PSA's low-income category indices, available nationally from 2013, point to the same categories: the twelve-month response of the low-income food index is {{ n.why_c01_b30 }} against {{ n.why_c01_all }} in the headline index, and that of housing and utilities, which includes cooking fuels, {{ n.why_c04_b30 }} against {{ n.why_c04_all }}.

Table: Table 5. The gap implied by spending shares alone, twelve months after a 1% rise in retail fuel prices

{{ t.decomp }}

::: {custom-style="Table Note"}
*Notes:* Descriptive calculation, equation (15). Response: twelve-month cumulative response of the national headline index of each category (Newey–West standard errors in parentheses). Contribution = response × (share, all − share, low-income) ÷ 100; positive values push toward a progressive gap. Budget shares: 2018.
:::

## 4.4 Does geography matter?

Yes, but not in the way poverty or diet would suggest (Figure 5, Table 6). Six months after a 1% fuel shock, the response of the headline price level ranges from {{ pn.geo_all_c6_min }}% in {{ pn.geo_all_c6_min_name }} to {{ pn.geo_all_c6_max }}% in {{ pn.geo_all_c6_max_name }}, and the Wald test rejects equal responses ($W$ = {{ pn.geo_all_c6_wald }}, {% if pn.geo_all_c6_p == '0.000' %}*p* < 0.001{% else %}*p* = {{ pn.geo_all_c6_p }}{% endif %}). The gap varies from {{ pn.geo_gap_c6_min }} in {{ pn.geo_gap_c6_min_name }} to {{ pn.geo_gap_c6_max }} in {{ pn.geo_gap_c6_max_name }}; it is negative in {{ 17 - pn.geo_gap_c6_npos }} of the 17 regions, and equal gaps are rejected at the 5% level ($W$ = {{ pn.geo_gap_c6_wald }}, *p* = {{ pn.geo_gap_c6_p }}). The regressive effect is largest in {{ pn.geo_gap_top3 }}.

The regional differences do not follow poverty or food spending. Across the 17 regions, the correlation of the six-month gap with the 2018 poverty rate is {{ pn.geo_gap_c6_corr_pov }}, and with the food budget share {{ pn.geo_gap_c6_corr_food }}; after twelve months both are close to zero ({{ pn.geo_gap_c12_corr_pov }} and {{ pn.geo_gap_c12_corr_food }}). Poorer regions are therefore not a reliable guide to where low-income households are hit hardest.

![Figure 5. Region-specific cumulative responses six months after a 1% rise in retail fuel prices, with 90% confidence intervals: (a) price level of all households; (b) gap between all households and low-income households. Dashed lines: pooled estimates.](../output/figures/figP5_regions.png){width=95%}

Table: Table 6. Region-specific responses six months after a 1% rise in retail fuel prices

{{ t.geo }}

::: {custom-style="Table Note"}
*Notes:* Equation (12) with the interactions of equation (13); region fixed effects; Driscoll–Kraay standard errors in parentheses. Poverty: 2018 poverty incidence. Food share: 2018 food share of all households' basket in the region. \* *p* < 0.10, \*\* *p* < 0.05, \*\*\* *p* < 0.01.
:::

## 4.5 Robustness

The results survive both checks (Table 7). With the world crude price in pesos as the shock, the twelve-month response of the price level is {{ pn.crude_all_c12 }}% for all households and {{ pn.crude_b30_c12 }}% for low-income households, about {{ pn.p_crude_share }}% of the retail estimate, as expected when crude oil is one part of the pump price. The gap remains negative and significant: {{ pn.rob_crude_c6 }} ({{ pn.rob_crude_c6_se }}) after six months. Leaving out each region in turn keeps the six-month gap between {{ pn.loo_min }} and {{ pn.loo_max }}{% if pn.loo_sig_all %}, significant in every case{% endif %}, so no single region drives the result.

Table: Table 7. Robustness checks

{{ t.robust }}

::: {custom-style="Table Note"}
*Notes:* Cumulative responses per 1% shock, 17-region panel, region fixed effects; Driscoll–Kraay standard errors in parentheses. Crude oil: Dubai benchmark in pesos. \* *p* < 0.10, \*\* *p* < 0.05, \*\*\* *p* < 0.01.
:::

Two further results qualify the finding. The gap is concentrated in the first half of the sample: {{ pn.rob_p1_c6 }} ({{ pn.rob_p1_c6_se }}) for shock dates in 2001–2012, against {{ pn.rob_p2_c6 }} ({{ pn.rob_p2_c6_se }}) in 2013–2026. And when the regression also controls for world food prices, the six-month gap falls to {{ pn.rob_food_c6 }} ({{ pn.rob_food_c6_se }}). This admits two readings. If food is the channel through which fuel reaches low-income households, controlling for food prices removes part of the effect being measured [@angrist_pischke_2009]. Alternatively, a common commodity cycle, such as a rise in world demand [@kilian_2009], may raise oil and food prices together. The data cannot separate the two.

## 4.6 Discussion

The results revise the cross-country conclusion. Budget shares alone make fuel price shocks progressive in the Philippines as elsewhere, but the official low-income index shows the opposite, because the goods that low-income households buy within food and utilities become relatively more expensive after a fuel shock. Measures that rely on spending shares, including @kpodar_liu_2022 and @dorband_etal_2019, may therefore overstate how progressive fuel price increases are wherever poorer households buy different goods within a category. The finding agrees with @jaravel_2021: broad categories hide inflation inequality. It also agrees with @allon_pineda_etal_2026 that the indirect effects of oil, through other prices, dominate the direct effect.

# Chapter 5. Summary, conclusions and recommendations

## 5.1 Summary of findings

This study estimated how retail fuel prices pass through to the price level of low-income households and of all households in 17 Philippine regions, 2001–2026, with panel local projections. *Pass-through:* a 1% rise in retail fuel prices raises the price level of all households by {{ pn.p_all_c0 }}% within the month and {{ pn.p_all_c12 }}% after a year, and that of low-income households by {{ pn.p_b30_c12 }}% after a year. *Who pays more:* low-income households, by {{ pn.gap_c6|replace("−", "") }} percentage points after six months, about {{ pn.gap_rel_pct }}% more; spending shares predict the opposite ({{ n.gap_weights_only }}), so the difference arises within categories, mainly food. *Geography:* the regions respond differently, significantly so, but the differences do not follow poverty or food shares. *Robustness:* the gap remains negative with the world crude price as the shock ({{ pn.rob_crude_c6 }}) and without any single region ({{ pn.loo_min }} to {{ pn.loo_max }}).

## 5.2 Conclusions

Fuel price shocks are regressive in the Philippines: they raise the prices of low-income households more than those of all households. The cross-country conclusion that they are progressive rests on spending shares and misses what happens within categories. Where a household lives changes how much its prices rise, but regional poverty is not the right guide to that difference. The gap is clearest in 2001–2012 and moves with world food prices.

## 5.3 Recommendations

*For fiscal policy:* broad relief on gasoline and diesel taxes is poorly targeted, because motor fuel is {{ n.w_fuel_all }}% of the budget of all households and only {{ n.w_fuel_b30 }}% of that of low-income households, and most of their burden arrives through other prices. *For social protection:* fuel-related top-ups to cash transfers should be sized with the low-income price index, region by region, rather than with headline inflation or regional poverty rates. *For food and transport policy:* the channels that matter for low-income households, food and fares, are reached more directly by food supply and fare measures than by fuel tax relief. *For the PSA:* publishing the low-income category indices by region would let the within-category channel be traced region by region. *For future research:* indices for finer income groups, and an external measure of oil supply shocks [@kilian_2009], would sharpen the comparison and its causal reading.

# References {-}

::: {#refs}
:::

# Appendix A. Replicating the results in Stata {-}

The data and Stata 17 do-files that accompany this paper rebuild every estimate in Chapters 4 and 5. Start Stata in the folder that holds the do-files and run them in order, in one session. Table A1 lists the steps and the number each one should reproduce. Step 8 compares every Stata estimate with the Python estimate; point estimates agree to about 10⁻⁶.

Table: Table A1. The Stata do-files and what they reproduce

| Step | Do-file | What it does | Result to check |
|------|----------------------|-------------------------------------------------|--------------------------|
| 0 | `00_setup.do` | Finds the data, installs `xtscc` | — |
| 1 | `01_data.do` | Reads the panel, declares it, builds lags and leads | 17 regions, balanced |
| 2 | `02_one_horizon.do` | One local projection by hand (*h* = 6) | {{ pn.p_all_c6 }} ({{ pn.p_all_c6_se }}) |
| 3 | `03_pass_through.do` | Table 4, both groups | {{ pn.p_all_c12 }}; {{ pn.p_b30_c12 }} at 12 months |
| 4 | `04_gap.do` | Table 4, the gap | {{ pn.gap_c6 }} ({{ pn.gap_c6_se }}) |
| 5 | `05_why.do` | Table 5 | {{ n.gap_weights_only }} |
| 6 | `06_geography.do` | Table 6, Wald tests | *W* = {{ pn.geo_gap_c6_wald }} |
| 7 | `07_robustness.do` | Table 7 | {{ pn.rob_crude_c6 }}; {{ pn.loo_min }} to {{ pn.loo_max }} |
| 8 | `08_check.do` | Compares with Python | differences < 10⁻⁶ |
| 9 | `09_figures.do` | Figures 3–5 and the trends | four PNG files |

The data files are `regional_panel.csv` (17 regions × 392 months), `national_monthly.csv` (national series), `weights_2018.csv` (budget shares) and `region_info.csv` (poverty and food shares). The workbook `stata_data.xlsx` holds the same tables with a dictionary of every variable.
