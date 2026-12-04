import pandas as pd
import numpy as np
from scipy import stats

data = pd.read_csv("data/fake_study.csv")

summary = (
    data
    .query("completed == True")
    .assign(pay=lambda d: d["minutes"]/60*9)
    .groupby("arm")
    .agg(n=("id", "count"), mean_score=("score", "mean"), total_pay=("pay", "sum"))
    .round(2)
    .reset_index()
)
print(summary)
# Exercise 1: Inspect and
# Exercise 2: Summarise
data.info()
data.describe()
summary_by_arm = (
    data
    .groupby("arm")
    .agg(score_mean=("score", "mean"), completion_rate=("completed", "mean"), n=("id", "count"))
    .round(2)
    .reset_index()           
)

print(summary_by_arm)
summary_by_arm_country = (
    data
    .groupby(['arm', 'country'])
    .agg(score_mean=("score", "mean"), completion_rate=("completed", "mean"), n=("id", "count"))
    .round(2)
    .reset_index()
)

print(summary_by_arm_country)
# Exercise 3: Mutate
data = data.assign(
    payment=lambda d: np.where(
        ~d["completed"], 0,
        d["minutes"] / 60 * 9 + np.where(d["score"] >= 8, 0.5, 0),
    )
)

cost_per_arm = data.groupby("arm").agg(total_cost=("payment", "sum")).reset_index()

print(cost_per_arm)

mean_pay_by_arm = data.groupby("arm").agg(mean_pay=("payment", "mean")).reset_index()

print(mean_pay_by_arm)
# Exercise 4: Join
country_data = pd.DataFrame({
    "country": ["USA", "Brasil", "China", "Turkiye", "Norway"],
    "region": ["NA", "SA", "AS", "ME", "EU"]
})

print(country_data)
data =data.merge(country_data, on="country", how="left")
# Exercise 5: Balance Table
country_share = pd.crosstab(data["arm"], data["country"], normalize="index")
mean_age = data.groupby("arm")["age"].mean().rename("mean_age")

balance = (
    pd.concat([mean_age, country_share.add_prefix("Share_")], axis=1)
    .round(2)
)
balance.T 
data.to_excel("data/fake_study.xlsx", index=False)
# Exercise 6: Test


ctrl = data.query("arm == 'control'")["score"]
treat = data.query("arm == 'treatment'")["score"]   

res = stats.ttest_ind(ctrl, treat, equal_var=False)

ci = res.confidence_interval()

print(f"Mean score: control {ctrl.mean():.2f}, treatment {treat.mean():.2f}")
print(f"Difference: {ctrl.mean() - treat.mean():.2f}, 95% CI: {ci.low:.2f} to {ci.high:.2f}")
print(f"Welch's t-test: t={res.statistic:.2f}, p={res.pvalue:.3f}")