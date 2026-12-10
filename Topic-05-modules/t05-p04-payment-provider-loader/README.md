# Payment Provider Loader

A Python package that dynamically loads payment providers based on
application configuration.

## Features

- Dynamic imports using importlib.
- Supports Razorpay and Stripe.
- Custom ProviderNotFoundError exception.
- Avoids importing every provider at startup.
- Configuration-driven provider selection.

## Project Structure

- payments: Main package.
- providers: Contains individual payment provider modules.
- exceptions.py: Defines custom exceptions.

## Installation

```bash
py -m pip install -e .