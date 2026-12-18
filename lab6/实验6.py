import pandas as pd

df = pd.read_csv("药品销售数据.csv")
df = df.dropna()
print("=====要求1：去除空值后的第一条记录=====")
print(df.iloc[0])


shishou_col = df["实收金额"]
print("\n=====要求2：实收金额统计结果=====")
print("最大值：", shishou_col.max())
print("最小值：", shishou_col.min())
print("均值：", shishou_col.mean())
print("总和：", shishou_col.sum())
print("方差：", shishou_col.var())


df["单价"] = df.apply(lambda x: x["应收金额"] / x["销售数量"], axis=1)
df["折扣"] = df.apply(lambda x: x["实收金额"] / x["应收金额"], axis=1)

print("\n=====要求3：增加单价、折扣后前5行数据=====")
print(df[["应收金额","销售数量","实收金额","单价","折扣"]].head())


group_sum = df.groupby("商品名称")["销售数量"].sum()
result_sort = group_sum.sort_values(ascending=False)

print("\n=====要求4：各商品总销量（降序）=====")
print(result_sort)
