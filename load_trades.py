import pandas as pd

trades = pd.read_csv(
    "fx_trades.csv",
    parse_dates=["trade_date", "settlement_date"],
)

print(trades.to_string(index=False))
print(f"\nRows and columns: {trades.shape}")
print(f"Settlement date type: {trades['settlement_date'].dtype}")

###############################################################


shared_columns = ["trade_id", "settlement_date", "status"]

payments = trades[shared_columns + ["pay_currency", "pay_amount"]].rename(
    columns={"pay_currency": "currency", "pay_amount": "amount"}
)
payments["direction"] = "Outflow"

receipts = trades[shared_columns + ["receive_currency", "receive_amount"]].rename(
    columns={"receive_currency": "currency", "receive_amount": "amount"}
)
receipts["direction"] = "Inflow"

cash_flows = pd.concat([payments, receipts], ignore_index=True)
cash_flows = cash_flows.sort_values("trade_id", kind="stable")

print("\nCash flows")
print(cash_flows.to_string(index=False))
print(f"\nCash-flow rows: {len(cash_flows)}")

########################################

pending = cash_flows.loc[cash_flows["status"] == "Pending"]


summary = pending.pivot_table(
    index=["settlement_date", "currency"],
    columns="direction",
    values="amount",
    aggfunc="sum",
    fill_value=0,
).reindex(columns=["Inflow", "Outflow"], fill_value=0)



summary["Net"] = summary["Inflow"] - summary["Outflow"]
print(summary.reset_index().to_string(index=False))





########################################

cash_flows.to_csv("cash_flows.csv", index=False, date_format="%Y-%m-%d")

