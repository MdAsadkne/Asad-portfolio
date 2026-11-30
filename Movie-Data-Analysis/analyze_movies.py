import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
parser=argparse.ArgumentParser(description="Explore movie metadata")
parser.add_argument("--input",default="movies.csv")
parser.add_argument("--output",default="output")
args=parser.parse_args()
df=pd.read_csv(args.input)
required={"title","genres","vote_average","popularity","release_date"}
missing=required-set(df.columns)
if missing:raise SystemExit("Missing columns: "+", ".join(sorted(missing)))
df["release_date"]=pd.to_datetime(df["release_date"],errors="coerce")
df["release_year"]=df.release_date.dt.year
df["vote_average"]=pd.to_numeric(df.vote_average,errors="coerce")
df["popularity"]=pd.to_numeric(df.popularity,errors="coerce")
out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
print(f"Rows: {len(df):,}")
print(f"Year range: {df.release_year.min()}–{df.release_year.max()}")
print("\nTop-rated titles:")
print(df[df.popularity>=5].nlargest(10,"vote_average")[["title","vote_average","release_year"]].to_string(index=False))
genres=df.assign(genre=df.genres.fillna("").str.split("|")).explode("genre")
counts=genres[genres.genre.ne("")].groupby("genre").size().sort_values(ascending=False)
print("\nGenre counts:\n",counts.head(15).to_string())
counts.head(15).sort_values().plot(kind="barh",title="Most common genres")
plt.xlabel("Movie count");plt.tight_layout();plt.savefig(out/"genre_counts.png",dpi=160)
df.groupby("release_year").size().dropna().plot(title="Movies by release year")
plt.xlabel("Release year");plt.ylabel("Movie count");plt.tight_layout();plt.savefig(out/"release_years.png",dpi=160)
print("Charts saved to",out.resolve())