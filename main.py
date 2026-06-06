# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

class BitcoinPriceAnalyzer(gl.Contract):
    latest_analysis: str

    def __init__(self) -> None:
        self.latest_analysis = "No data analyzed yet"

    @gl.public.write
    def analyze_btc_price(self, price_data: str) -> str:
        prompt = "You are an expert crypto analyst. Analyze the provided Bitcoin price data or market news. Provide a short price trend forecast: BULLISH, BEARISH, or NEUTRAL. Give a brief reasoning. Data: " + price_data
        
        result = gl.call_llm(prompt)
        self.latest_analysis = result
        return result

    @gl.public.view
    def get_latest_analysis(self) -> str:
        return self.latest_analysis
