If you want complete control over your code, infrastructure, and data without being locked into a subscription, several excellent open-source automated trading platforms integrate perfectly with modern brokers.

### 🐋 The Core Engines (Highly Modular)

* **[LEAN (by QuantConnect)](https://www.quantconnect.com/)**: QuantConnect's entire underlying algorithmic engine is open-source. Written in C# but fully supporting Python, you can pull down the LEAN engine from GitHub to run local backtests and drive live execution on your own local machine or server entirely for free.
* **[NautilusTrader](https://nautilustrader.io/)**: A production-grade, high-performance algorithmic trading platform. It features a ultra-fast Rust-native core with a Python interface, giving you nanosecond-resolution event-driven backtesting and live trading parity across multiple asset classes (equities, FX, crypto).
* **[StockSharp](https://github.com/stocksharp/stocksharp)**: A massively popular .NET / C# open-source project. It provides a complete automated trading framework including a visual strategy designer, terminal charting, and a market data downloader.

### 🐍 Python-Specific Frameworks

* **[OpenAlgo](https://github.com/marketcalls/openalgo)**: A newer, self-hosted open-source framework built on Python Flask and React. It functions as a complete local trading surface that lets you host custom Python scripts, build no-code drag-and-drop workflows, and route incoming webhooks (like TradingView alerts) seamlessly to your broker.
* **[roboquant.py](https://github.com/neurallayer/roboquant.py)**: A very clean, flexible, and fast open-source algorithmic trading platform built specifically for Python (with a Kotlin variation also available). It's designed to have minimal dependencies, making it very straightforward to design a strategy and connect it to a broker.

### 🪙 Crypto-Focused Bots (With Massive Communities)

* **[Freqtrade](https://github.com/freqtrade/freqtrade)**: One of the most active open-source crypto trading bots on GitHub. Written in Python, it includes powerful backtesting, hyper-optimization (machine learning parameter tuning), a built-in WebUI, and full control via Telegram.
* **[Hummingbot](https://hummingbot.org/)**: An Apache 2.0 open-source Python framework designed heavily around automated market-making and arbitrage. It connects to dozens of centralized and decentralized exchanges.
* **[Jesse](https://jesse.trade/)**: An open-source, advanced Python framework specialized for crypto strategies. It focuses heavily on avoiding "look-ahead bias" in backtests and includes native integrations for AI/machine learning packages.