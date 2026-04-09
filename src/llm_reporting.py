"""
LLM Reporting with Ollama - Local Healthcare Reports
"""

import json
import requests
from datetime import datetime

class OllamaReporter:
    def __init__(self, model="phi3"):
        self.model = model
        self.ollama_url = "http://localhost:11434/api/generate"
    
    def generate(self, prompt):
        """Call Ollama API"""
        try:
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.3, "num_predict": 300}
                },
                timeout=30
            )
            if response.status_code == 200:
                return response.json()["response"]
            else:
                return f"Ollama error: {response.status_code}"
        except Exception as e:
            return f"Ollama not running: {e}"
    
    def analyze_data(self, data):
        """Generate AI analysis from extracted data"""
        data_text = json.dumps(data[:5], indent=2)
        
        prompt = f"""
You are a healthcare data analyst. Analyze this staff data:

{data_text}

Provide:
1. One sentence summary
2. Data quality observation
3. One recommendation

Keep response under 150 words.
"""
        return self.generate(prompt)

def load_data(filename="reports/employees.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []

def main():
    print("=" * 60)
    print("LLM REPORTING WITH OLLAMA")
    print("=" * 60)
    
    data = load_data()
    if not data:
        print("No data found. Run healthcare_scraper.py first.")
        return
    
    print(f"\nLoaded {len(data)} records")
    
    reporter = OllamaReporter(model="phi3")
    
    print("\nGenerating AI analysis...")
    analysis = reporter.analyze_data(data)
    
    print("\n" + "=" * 60)
    print("AI GENERATED REPORT")
    print("=" * 60)
    print(analysis)
    
    # Save report
    report = {
        "generated_at": datetime.now().isoformat(),
        "total_records": len(data),
        "analysis": analysis
    }
    
    with open("reports/ollama_report.json", "w") as f:
        json.dump(report, f, indent=2)
    
    with open("reports/ollama_report.txt", "w") as f:
        f.write(analysis)
    
    print("\n📁 Reports saved in reports/ directory")

if __name__ == "__main__":
    main()
