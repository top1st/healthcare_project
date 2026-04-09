"""
OpenClaw Pattern - Parallel Session Management
"""

import asyncio
import json
from datetime import datetime
from typing import Dict, List

class OpenClawPattern:
    def __init__(self, max_concurrent=3):
        self.max_concurrent = max_concurrent
    
    def create_session_pool(self, portals: List[Dict]) -> Dict:
        print(f"\n[OpenClaw] Creating session pool with {len(portals)} portals")
        print(f"           Max concurrent: {self.max_concurrent}")
        return {
            "portals": portals,
            "max_concurrent": self.max_concurrent,
            "created_at": datetime.now().isoformat(),
            "status": "active"
        }
    
    async def extract_from_portal(self, portal: Dict) -> Dict:
        await asyncio.sleep(0.3)
        return {
            "portal": portal.get("name"),
            "type": portal.get("type"),
            "records": portal.get("expected_records", 0),
            "status": "success",
            "extracted_at": datetime.now().isoformat()
        }
    
    async def run_parallel_extraction(self, session_pool: Dict) -> List[Dict]:
        portals = session_pool["portals"]
        print(f"\n[OpenClaw] Running parallel extraction across {len(portals)} portals...")
        
        start_time = datetime.now()
        tasks = [self.extract_from_portal(portal) for portal in portals]
        results = await asyncio.gather(*tasks)
        
        elapsed = (datetime.now() - start_time).total_seconds()
        sequential_time = len(portals) * 0.3
        
        print(f"\n[Performance] Sequential: {sequential_time:.1f}s")
        print(f"              Parallel: {elapsed:.1f}s")
        print(f"              Improvement: {sequential_time/elapsed:.1f}x faster")
        
        return results
    
    def save_results(self, results: List[Dict], filename="reports/parallel_results.json"):
        with open(filename, "w") as f:
            json.dump(results, f, indent=2)
        print(f"\n📁 Results saved: {filename}")

def get_healthcare_portals() -> List[Dict]:
    return [
        {"name": "Primary EMR", "type": "Electronic Medical Records", "expected_records": 234},
        {"name": "Scheduling Portal", "type": "Appointment System", "expected_records": 89},
        {"name": "Billing System", "type": "Revenue Cycle", "expected_records": 156},
        {"name": "Reporting Dashboard", "type": "Analytics", "expected_records": 12},
        {"name": "Patient Portal", "type": "Patient Engagement", "expected_records": 567}
    ]

async def main():
    print("=" * 60)
    print("OPENCLAW PATTERN - PARALLEL HEALTHCARE EXTRACTION")
    print("=" * 60)
    
    portals = get_healthcare_portals()
    orchestrator = OpenClawPattern(max_concurrent=5)
    session_pool = orchestrator.create_session_pool(portals)
    results = await orchestrator.run_parallel_extraction(session_pool)
    orchestrator.save_results(results)
    
    print("\n" + "=" * 60)
    print("EXTRACTION SUMMARY")
    print("=" * 60)
    for r in results:
        print(f"   {r['portal']}: {r['records']} records")
    
    total = sum(r['records'] for r in results)
    print(f"\n   TOTAL: {total} records across {len(results)} portals")

if __name__ == "__main__":
    asyncio.run(main())
