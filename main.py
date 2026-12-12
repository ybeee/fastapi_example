"""Lotto number generator API.

Run locally:
    uvicorn main:application --reload
"""
import numpy as np
from fastapi import FastAPI, Path

# Lotto numbers are drawn from 1..45 (Korean Lotto 6/45).
LOTTO_RANGE = range(1, 46)
NUMBERS_PER_SET = 6
MAX_SETS = 100

application = FastAPI(
    title="Lotto Number API",
    description="Generates random Lotto 6/45 number sets. A small FastAPI + Docker deployment example.",
    version="1.0.0",
)


def draw_numbers() -> str:
    """Draw one sorted set of 6 unique numbers, formatted like '[ 3 11 19 27 33 42]'."""
    return str(np.sort(np.random.choice(LOTTO_RANGE, size=NUMBERS_PER_SET, replace=False)))


@application.get("/", summary="Draw one set")
def lotto_number():
    return draw_numbers()


@application.get("/{count}", summary="Draw several sets")
def lotto_number_maker(count: int = Path(..., ge=1, le=MAX_SETS, description="How many sets to draw")):
    return {i: draw_numbers() for i in range(1, count + 1)}
