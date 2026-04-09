from pathlib import Path

import adata

"""
会在 data 目录生成 3 个文件：
data/all_stocks.csv：完整表格（stock_code, short_name, exchange, list_date 等）
data/all_stocks.json：完整结构化 JSON，便于后续程序读取
data/all_stocks_for_model.txt：给模型用的清单文本（每行：代码,简称,交易所）
这样你后续微调时，可以直接把 all_stocks_for_model.txt 作为“可用股票列表”上下文注入；如果训练脚本需要结构化输入，用 all_stocks.json 更方便。
"""
def save_stock_files():
    # 输出目录：项目根目录/data
    project_root = Path(__file__).resolve().parents[1]
    out_dir = project_root / "data"
    out_dir.mkdir(parents=True, exist_ok=True)

    res_df = adata.stock.info.all_code()

    csv_path = out_dir / "all_stocks.csv"
    json_path = out_dir / "all_stocks.json"
    txt_path = out_dir / "all_stocks_for_model.txt"

    # 完整字段，便于回溯和分析
    res_df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    res_df.to_json(json_path, orient="records", force_ascii=False, indent=2)

    # 给模型的股票清单（每行一只）
    with txt_path.open("w", encoding="utf-8") as f:
        f.write("以下是可用股票列表（代码,简称,交易所）:\n")
        for _, row in res_df.iterrows():
            f.write(f"{row['stock_code']},{row['short_name']},{row['exchange']}\n")

    print(f"已保存: {csv_path}")
    print(f"已保存: {json_path}")
    print(f"已保存: {txt_path}")
    print(f"总计股票数: {len(res_df)}")
    print(res_df.head())


if __name__ == "__main__":
    save_stock_files()
