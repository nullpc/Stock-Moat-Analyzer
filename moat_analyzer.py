import yfinance as yf
import sys
from colorama import Fore, Style, init

init(autoreset=True)

def analyze_company(ticker):
    print(f"{Fore.YELLOW}Fetching data for {ticker}...{Style.RESET_ALL}")
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        name = info.get('longName', 'Unknown')
        gross_margin = info.get('grossMargins', 0)
        roe = info.get('returnOnEquity', 0)
        debt_to_equity = info.get('debtToEquity', 150)
        
        score = 0
        print(f"\n{Style.BRIGHT}--- {name} ({ticker}) ---")
        
        if gross_margin > 0.40:
            score += 40
            print(f"{Fore.GREEN}[+] High Moat: Strong Pricing Power ({gross_margin:.1%})")
        else:
            print(f"{Fore.RED}[-] Weak Moat: Low Margins ({gross_margin:.1%})")

        if roe > 0.15:
            score += 40
            print(f"{Fore.GREEN}[+] High Moat: Excellent ROE ({roe:.1%})")
        else:
            print(f"{Fore.RED}[-] Weak Moat: Average Efficiency ({roe:.1%})")

        if debt_to_equity < 100:
            score += 20
            print(f"{Fore.GREEN}[+] Low Debt Risk (D/E: {debt_to_equity/100:.2f})")
        else:
            print(f"{Fore.RED}[-] High Debt Risk (D/E: {debt_to_equity/100:.2f})")

        print(f"\n{Style.BRIGHT}FINAL MOAT SCORE: {score}/100")
        
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        query = sys.argv[1].upper()
    else:
        query = input("Enter Stock Name or Ticker: ").strip().upper()

    # SMART SEARCH LOGIC
    print(f"{Fore.CYAN}Searching for best match for '{query}'...{Style.RESET_ALL}")
    search = yf.Search(query, max_results=1)
    
    if search.quotes:
        # Pick the first (best) match
        ticker_in = search.quotes[0]['symbol']
        print(f"{Fore.GREEN}Match found: {ticker_in}{Style.RESET_ALL}")
    else:
        # Fallback to your original logic if search fails
        ticker_in = query
        if not "." in ticker_in and len(ticker_in) >= 4:
            ticker_in = f"{ticker_in}.NS"

    analyze_company(ticker_in)  
