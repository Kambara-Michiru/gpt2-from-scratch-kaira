"""実験スクリプト共通の準備（リポジトリ直下を import パスに追加し、図の保存先を返す）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

FIG_DIR = os.path.join(ROOT, "docs", "figures")
OUT_DIR = os.path.join(ROOT, "outputs")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)


def fig_path(name):
    return os.path.join(FIG_DIR, name)


def out_path(name):
    return os.path.join(OUT_DIR, name)


def header(title):
    print("=" * 60)
    print(title)
    print("=" * 60)
