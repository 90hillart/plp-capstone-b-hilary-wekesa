# PESAPAP GROWTH ANALYTICS
## Executive Summary

**Project:** PesaPap Growth Analytics  
**Track:** B – Fintech and Mobile Money  
**Prepared for:** Head of Growth and Customer Experience  
**Prepared by:** Hillary Wekesa  
**Reporting date:** December 2026

---

## 1. Executive Overview

PesaPap Growth Analytics examines customer acquisition, transaction behaviour, product performance, geographic activity, customer retention, and onboarding conversion for a fictional Kenyan digital-payments platform.

The analysis uses synthetic user, transaction, and experiment datasets to demonstrate how data analytics can support evidence-based growth decisions.

The central business objective is to identify opportunities to improve customer engagement, increase transaction activity, strengthen retention, and allocate growth resources more effectively.

## 2. Business Problem

Digital payment platforms must continually acquire customers while ensuring that those customers remain active and transact regularly.

Without reliable performance monitoring, management may struggle to identify valuable customer segments, underperforming acquisition channels, changes in transaction activity, and weaknesses in onboarding.

PesaPap therefore requires an analytical framework that translates customer and transaction data into actionable growth insights.

## 3. Analytical Approach

The project applies the following methods:

- **Data preparation:** Data-quality assessment across accuracy, completeness, consistency, validity, uniqueness, and timeliness.
- **Exploratory data analysis:** Examination of transaction distributions, product performance, geographic patterns, acquisition channels, and customer behaviour.
- **SQL analysis:** Aggregation, joins, filtering, common table expressions, ranking, and cohort retention analysis.
- **Customer analytics:** Recency, frequency, and monetary (RFM) segmentation.
- **Statistical evaluation:** Comparison of onboarding experiment conversion rates using a two-proportion z-test and chi-square test.
- **Performance reporting:** KPI scorecards and visual reporting.

## 4. Key Experimental Finding

The synthetic onboarding experiment produced the following conversion results:

| Metric | Group A | Group B |
|---|---:|---:|
| Conversion rate | 10.46% | 13.81% |

Group B achieved an absolute conversion improvement of approximately **3.34 percentage points**.

The two-proportion z-test produced a p-value of **0.005168**, while the chi-square test produced a p-value of **0.006134**.

Both results are below the 0.05 significance threshold. This provides statistically significant evidence of a difference in conversion performance between the two groups.

**Interpretation:** Group B is the stronger-performing onboarding variant in this experiment. Management should consider further testing and evaluating its implementation before wider rollout.

## 5. Business Recommendations

1. **Improve onboarding:** Investigate and validate the Group B experience before considering broader adoption.
2. **Strengthen retention:** Use cohort analysis to identify where customer engagement declines and design targeted re-engagement strategies.
3. **Prioritise valuable customers:** Apply RFM segmentation to distinguish high-value, regular, and at-risk customer groups.
4. **Optimise acquisition:** Compare channel performance using customer activity and transaction value rather than acquisition volume alone.
5. **Improve product strategy:** Use product and county performance analysis to guide marketing and service investment.
6. **Monitor performance:** Establish recurring KPI reporting for transaction value, active customers, transaction frequency, and conversion.

## 6. KPI Framework

The project evaluates the following performance indicators:

| KPI | Business purpose |
|---|---|
| Total transaction value | Measures transaction value generated |
| Total transactions | Measures platform activity |
| Active customers | Measures customer engagement |
| Average transaction value | Measures average transaction size |
| Transactions per customer | Measures transaction frequency |
| Onboarding conversion rate | Measures acquisition-to-conversion effectiveness |
| Month-1 cohort retention | Measures continued customer activity |

## 7. Limitations

The datasets are synthetic and generated for educational and analytical purposes. They do not represent actual PesaPap customers or real Kenyan mobile-money transactions.

The experiment results demonstrate statistical testing techniques but should not be treated as evidence of real-world product performance.

Cohort retention is based on customers' first observed transaction month. It therefore measures transactional activity rather than retention from registration.

Further validation using representative production data and a properly controlled experiment would be required before making operational decisions.

## 8. Conclusion

PesaPap Growth Analytics demonstrates how structured data preparation, SQL, Python, statistical testing, and visual reporting can support customer-growth decisions.

The onboarding experiment identifies Group B as the stronger-performing variant, while the wider analytical framework provides a foundation for understanding customer value, transaction behaviour, and retention.

The recommended next step is to validate these findings using real operational data and establish a continuous growth-monitoring process.

---

**Prepared by:** Hillary Wekesa  
**Project:** PesaPap Growth Analytics  
**Track:** B – Fintech and Mobile Money
