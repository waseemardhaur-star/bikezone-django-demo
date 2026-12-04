#!/bin/bash
# Run this locally BEFORE every `git push` that deploys to Vercel.
# Vercel's @vercel/python builder only runs `pip install`; it does not
# run collectstatic for us, so we generate staticfiles/ here and commit
# it, and WhiteNoise serves it straight out of the deployed bundle.
set -e
pip install -r requirements.txt
python manage.py collectstatic --noinput
