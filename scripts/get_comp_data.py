#!/usr/bin/env python

import kagglehub
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())
def get_competition_files():
    try:
        kagglehub.competition_download('novartis-breastcancer', output_dir = 'data/raw', force_download = True)
        return True
    except Exception as e:
        print(f"Unable to access competition data: {e}")
        return False

if __name__ == "__main__":
    get_competition_files()