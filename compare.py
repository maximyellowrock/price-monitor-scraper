import glob
import pandas as pd

# Find all data files and sort them by date (the date is in the file name)
files = sorted(glob.glob("data/books_*.csv"))
if len(files) < 2:
    print("You need at least 2 files to compare.")
    raise SystemExit

old_path, new_path = files[-2], files[-1]
print(f"Old: {old_path}\nNew: {new_path}\n")

old = pd.read_csv(old_path)
new = pd.read_csv(new_path)

# Join the two tables on the product link (like a FULL OUTER JOIN in SQL)
merged = new.merge(
    old,
    on="link",
    how="outer",
    suffixes=("_new", "_old"),
    indicator=True,
)

# 1) Price changes
both = merged[merged["_merge"] == "both"].copy()
changed = both[both["price_new"] != both["price_old"]].copy()
changed["change"] = (changed["price_new"] - changed["price_old"]).round(2)
changed["change_pct"] = (changed["change"] / changed["price_old"] * 100).round(1)

# 2) New products  3) Removed products
new_books = merged[merged["_merge"] == "left_only"]
removed_books = merged[merged["_merge"] == "right_only"]

print(f"Price changes: {len(changed)}")
if len(changed) > 0:
    print(changed[["title_new", "price_old", "price_new", "change", "change_pct"]].to_string(index=False))

print(f"\nNew products: {len(new_books)}")
if len(new_books) > 0:
    print(new_books[["title_new", "price_new"]].to_string(index=False))

print(f"\nRemoved products: {len(removed_books)}")
if len(removed_books) > 0:
    print(removed_books[["title_old", "price_old"]].to_string(index=False))

# Save the report
changed[["title_new", "link", "price_old", "price_new", "change", "change_pct"]].to_csv(
    "data/price_changes.csv", index=False
)
print("\nReport saved: data/price_changes.csv")
