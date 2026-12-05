"""NorthAir Intelligence — Station Identity Resolver.

Deterministic reconciliation library mapping raw station identifiers and
names from CPCB/SPCB feeds into canonical WGS-84 station identities.
"""

from __future__ import annotations

import re
from typing import Any, Dict, Optional, Tuple
import pandas as pd

# Verified WGS-84 Coordinates (Source: CPCB Official CAAQM Registry cross-validated via OSM)
VERIFIED_STATION_METADATA: Dict[str, Dict[str, Any]] = {
    # Chandigarh UT (3 stations)
    "site_5127": {
        "name": "Sector-25, Chandigarh - CPCC",
        "city": "Chandigarh",
        "state": "Chandigarh",
        "agency": "CPCC",
        "lat": 30.7244,
        "lng": 76.7742,
    },
    "site_5491": {
        "name": "Sector 22, Chandigarh - CPCC",
        "city": "Chandigarh",
        "state": "Chandigarh",
        "agency": "CPCC",
        "lat": 30.7352,
        "lng": 76.7795,
    },
    "site_5582": {
        "name": "Sector-53, Chandigarh - CPCC",
        "city": "Chandigarh",
        "state": "Chandigarh",
        "agency": "CPCC",
        "lat": 30.6980,
        "lng": 76.7900,
    },

    # Delhi NCT (6 stations)
    "site_1420": {
        "name": "Ashok Vihar, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.6943,
        "lng": 77.1808,
    },
    "site_1422": {
        "name": "Dwarka-Sector 8, Delhi - DPCC ",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.5681,
        "lng": 77.0511,
    },
    "site_1426": {
        "name": "Narela, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.8565,
        "lng": 77.1013,
    },
    "site_1429": {
        "name": "Nehru Nagar, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.5561,
        "lng": 77.2560,
    },
    "site_1431": {
        "name": "Patparganj, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.6338,
        "lng": 77.2916,
    },
    "site_1434": {
        "name": "Wazirpur, Delhi - DPCC",
        "city": "Delhi",
        "state": "Delhi",
        "agency": "DPCC",
        "lat": 28.7046,
        "lng": 77.1660,
    },

    # Haryana (31 stations)
    "site_5052": {
        "name": "Patti Mehar, Ambala - HSPCB",
        "city": "Ambala",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 30.3783,
        "lng": 76.7762,
    },
    "site_5045": {
        "name": "Arya Nagar, Bahadurgarh - HSPCB",
        "city": "Bahadurgarh",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.6986,
        "lng": 76.9358,
    },
    "site_5060": {
        "name": "Nathu Colony, Ballabgarh - HSPCB",
        "city": "Ballabgarh",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.3382,
        "lng": 77.3230,
    },
    "site_5047": {
        "name": "H.B. Colony, Bhiwani - HSPCB",
        "city": "Bhiwani",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.7893,
        "lng": 76.1319,
    },
    "site_5339": {
        "name": "Mini Secretariat, Charkhi Dadri - HSPCB",
        "city": "Charkhi Dadri",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.5926,
        "lng": 76.2691,
    },
    "site_5044": {
        "name": "Municipal Corporation Office, Dharuhera -  HSPCB",
        "city": "Dharuhera",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.2113,
        "lng": 76.9601,
    },
    "site_263": {
        "name": "Sector- 16A, Faridabad - HSPCB",
        "city": "Faridabad",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4089,
        "lng": 77.3178,
    },
    "site_5340": {
        "name": "New Industrial Town, Faridabad - HSPCB",
        "city": "Faridabad",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4104,
        "lng": 77.2990,
    },
    "site_5341": {
        "name": "Sector 30, Faridabad - HSPCB",
        "city": "Faridabad",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4040,
        "lng": 77.3123,
    },
    "site_5342": {
        "name": "Sector 11, Faridabad - HSPCB",
        "city": "Faridabad",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4360,
        "lng": 77.3250,
    },
    "site_5054": {
        "name": "Huda Sector, Fatehabad - HSPCB",
        "city": "Fatehabad",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.5214,
        "lng": 75.4594,
    },
    "site_146": {
        "name": "Vikas Sadan, Gurugram - HSPCB",
        "city": "Gurugram",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4595,
        "lng": 77.0266,
    },
    "site_5025": {
        "name": "NISE Gwal Pahari, Gurugram - IMD",
        "city": "Gurugram",
        "state": "Haryana",
        "agency": "IMD",
        "lat": 28.4257,
        "lng": 77.1536,
    },
    "site_5344": {
        "name": "Teri Gram, Gurugram - HSPCB",
        "city": "Gurugram",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.3677,
        "lng": 77.0516,
    },
    "site_5345": {
        "name": "Sector-51, Gurugram - HSPCB",
        "city": "Gurugram",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.4484,
        "lng": 77.0626,
    },
    "site_5057": {
        "name": "Urban Estate-II, Hisar - HSPCB",
        "city": "Hisar",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.1492,
        "lng": 75.7217,
    },
    "site_5056": {
        "name": "Police Lines, Jind - HSPCB",
        "city": "Jind",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.3159,
        "lng": 76.3202,
    },
    "site_5072": {
        "name": "Rishi Nagar, Kaithal - HSPCB",
        "city": "Kaithal",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.8014,
        "lng": 76.3998,
    },
    "site_5049": {
        "name": "Sector-12, Karnal - HSPCB",
        "city": "Karnal",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.6857,
        "lng": 76.9905,
    },
    "site_5043": {
        "name": "Sector-7, Kurukshetra - HSPCB",
        "city": "Kurukshetra",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.9695,
        "lng": 76.8783,
    },
    "site_5055": {
        "name": "General Hospital, Mandikhera(Nuh) - HSPCB",
        "city": "Mandikhera",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.1053,
        "lng": 77.0027,
    },
    "site_5039": {
        "name": "Sector-2 IMT, Manesar - HSPCB",
        "city": "Manesar",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.3570,
        "lng": 76.9358,
    },
    "site_5053": {
        "name": "Shastri Nagar, Narnaul - HSPCB",
        "city": "Narnaul",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.0442,
        "lng": 76.1079,
    },
    "site_5050": {
        "name": "Shyam Nagar, Palwal - HSPCB",
        "city": "Palwal",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.1515,
        "lng": 77.3233,
    },
    "site_6011": {
        "name": "Amity University, Panchgaon - IITM",
        "city": "Panchgaon",
        "state": "Haryana",
        "agency": "IITM",
        "lat": 28.3760,
        "lng": 76.9830,
    },
    "site_161": {
        "name": "Sector-6, Panchkula - HSPCB ",
        "city": "Panchkula",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 30.6943,
        "lng": 76.8605,
    },
    "site_5048": {
        "name": "Sector-18, Panipat - HSPCB",
        "city": "Panipat",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.3909,
        "lng": 76.9636,
    },
    "site_147": {
        "name": "MD University, Rohtak - HSPCB",
        "city": "Rohtak",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.8955,
        "lng": 76.5826,
    },
    "site_5051": {
        "name": "F-Block, Sirsa - HSPCB",
        "city": "Sirsa",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 29.5351,
        "lng": 75.0269,
    },
    "site_5041": {
        "name": "Murthal, Sonipat - HSPCB",
        "city": "Sonipat",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 28.9975,
        "lng": 77.1026,
    },
    "site_5046": {
        "name": "Gobind Pura, Yamuna Nagar - HSPCB",
        "city": "Yamuna Nagar",
        "state": "Haryana",
        "agency": "HSPCB",
        "lat": 30.1250,
        "lng": 77.2823,
    },

    # Punjab (8 stations)
    "site_256": {
        "name": "Golden Temple, Amritsar - PPCB",
        "city": "Amritsar",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 31.6200,
        "lng": 74.8765,
    },
    "site_1549": {
        "name": "Hardev Nagar, Bathinda - PPCB",
        "city": "Bathinda",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 30.2110,
        "lng": 74.9455,
    },
    "site_1438": {
        "name": "Civil Line, Jalandhar - PPCB",
        "city": "Jalandhar",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 31.3260,
        "lng": 75.5762,
    },
    "site_1450": {
        "name": "Kalal Majra, Khanna - PPCB",
        "city": "Khanna",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 30.7067,
        "lng": 76.2179,
    },
    "site_253": {
        "name": "Punjab Agricultural University, Ludhiana - PPCB",
        "city": "Ludhiana",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 30.9100,
        "lng": 75.8116,
    },
    "site_255": {
        "name": "RIMT University, Mandi Gobindgarh - PPCB",
        "city": "Mandi Gobindgarh",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 30.6710,
        "lng": 76.3105,
    },
    "site_1437": {
        "name": "Model Town, Patiala - PPCB",
        "city": "Patiala",
        "state": "Punjab",
        "agency": "PPCB",
        "lat": 30.3398,
        "lng": 76.3869,
    },
    "site_1538": {
        "name": "Ratanpura, Rupnagar - Ambuja Cements",
        "city": "Rupnagar",
        "state": "Punjab",
        "agency": "Ambuja Cements",
        "lat": 30.9686,
        "lng": 76.5235,
    },
}

# Explicit historical name-to-canonical mappings for multiplexed / re-used station IDs
HISTORICAL_DISAMBIGUATION: Dict[Tuple[str, str], Dict[str, Any]] = {
    # site_5046 recoveries (Yamuna Nagar HSPCB multiplexing)
    ("site_5046", "Arya Nagar Bahadurgarh HSPCB"): {
        "canonical_id": "site_5045",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Arya Nagar, Bahadurgarh - HSPCB (multiplexed under site_5046 in history)",
    },
    ("site_5046", "Shyam Nagar Palwal HSPCB"): {
        "canonical_id": "site_5050",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Shyam Nagar, Palwal - HSPCB (multiplexed under site_5046 in history)",
    },
    ("site_5046", "Gobind Pura Yamuna Nagar HSPCB"): {
        "canonical_id": "site_5046",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Exact primary station for site_5046 (Gobind Pura, Yamuna Nagar - HSPCB)",
    },

    # site_5341 recoveries (Faridabad HSPCB multiplexing)
    ("site_5341", "New Industrial Town Faridabad HSPCB"): {
        "canonical_id": "site_5340",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical New Industrial Town, Faridabad - HSPCB (multiplexed under site_5341 in history)",
    },
    ("site_5341", "Sector 11 Faridabad HSPCB"): {
        "canonical_id": "site_5342",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Sector 11, Faridabad - HSPCB (multiplexed under site_5341 in history)",
    },
    ("site_5341", "Sector- 16A Faridabad HSPCB"): {
        "canonical_id": "site_263",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Sector- 16A, Faridabad - HSPCB (multiplexed under site_5341 in history)",
    },
    ("site_5341", "Sector 30 Faridabad HSPCB"): {
        "canonical_id": "site_5341",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Exact primary station for site_5341 (Sector 30, Faridabad - HSPCB)",
    },

    # site_5344 recoveries (Gurugram HSPCB/IMD multiplexing)
    ("site_5344", "NISE Gwal Pahari Gurugram IMD"): {
        "canonical_id": "site_5025",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical NISE Gwal Pahari, Gurugram - IMD (multiplexed under site_5344 in history)",
    },
    ("site_5344", "Sector-51 Gurugram HSPCB"): {
        "canonical_id": "site_5345",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Sector-51, Gurugram - HSPCB (multiplexed under site_5344 in history)",
    },
    ("site_5344", "Vikas Sadan Gurugram HSPCB"): {
        "canonical_id": "site_146",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Vikas Sadan, Gurugram - HSPCB (multiplexed under site_5344 in history)",
    },
    ("site_5344", "Teri Gram Gurugram HSPCB"): {
        "canonical_id": "site_5344",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Exact primary station for site_5344 (Teri Gram, Gurugram - HSPCB)",
    },

    # site_5582 recoveries (Chandigarh CPCC multiplexing)
    ("site_5582", "Sector 22 Chandigarh CPCC"): {
        "canonical_id": "site_5491",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Sector 22, Chandigarh - CPCC (multiplexed under site_5582 in history)",
    },
    ("site_5582", "Sector-25 Chandigarh CPCC"): {
        "canonical_id": "site_5127",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Name matches canonical Sector-25, Chandigarh - CPCC (multiplexed under site_5582 in history)",
    },
    ("site_5582", "Sector-53 Chandigarh CPCC"): {
        "canonical_id": "site_5582",
        "status": "VERIFIED",
        "confidence": "HIGH",
        "reason": "Exact primary station for site_5582 (Sector-53, Chandigarh - CPCC)",
    },
}

# The 37 non-target out-of-region stations multiplexed under site_5046
OUT_OF_REGION_5046: Dict[str, Dict[str, str]] = {
    "Adarsh Nagar Jaipur RSPCB": {"city": "Jaipur", "state": "Rajasthan", "agency": "RSPCB"},
    "Anthoni Pillai Nagar Gummidipoondi TNPCB": {"city": "Gummidipoondi", "state": "Tamil Nadu", "agency": "TNPCB"},
    "Ashwini Nagar Haveri KSPCB": {"city": "Haveri", "state": "Karnataka", "agency": "KSPCB"},
    "Darshan Nagar Chhapra BSPCB": {"city": "Chhapra", "state": "Bihar", "agency": "BSPCB"},
    "Deen Dayal Nagar Sagar MPPCB": {"city": "Sagar", "state": "Madhya Pradesh", "agency": "MPPCB"},
    "Diwator Nagar Koppal KSPCB": {"city": "Koppal", "state": "Karnataka", "agency": "KSPCB"},
    "Dnyaneshwar Nagar Solapur MPCB": {"city": "Solapur", "state": "Maharashtra", "agency": "MPCB"},
    "FTI Kidwai Nagar Kanpur UPPCB": {"city": "Kanpur", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Gurdeo Nagar Aurangabad BSPCB": {"city": "Aurangabad", "state": "Bihar", "agency": "BSPCB"},
    "Indra Nagar Jhunjhunu RSPCB": {"city": "Jhunjhunu", "state": "Rajasthan", "agency": "RSPCB"},
    "Jawahar Nagar Puducherry PPCC": {"city": "Puducherry", "state": "Puducherry", "agency": "PPCC"},
    "Kashiram Nagar Moradabad UPPCB": {"city": "Moradabad", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Krishna Nagar Bharatpur RSPCB": {"city": "Bharatpur", "state": "Rajasthan", "agency": "RSPCB"},
    "Lajpat Nagar Moradabad UPPCB": {"city": "Moradabad", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Lal Bahadur Shastri Nagar Kalaburagi KSPCB": {"city": "Kalaburagi", "state": "Karnataka", "agency": "KSPCB"},
    "Mahesh Nagar Malegaon MPCB": {"city": "Malegaon", "state": "Maharashtra", "agency": "MPCB"},
    "Mariam Nagar Purnia BSPCB": {"city": "Purnia", "state": "Bihar", "agency": "BSPCB"},
    "Nagar Nigam Prayagraj UPPCB": {"city": "Prayagraj", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Nehru Nagar Kanpur UPPCB": {"city": "Kanpur", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Pragati Nagar Pratapgarh RSPCB": {"city": "Pratapgarh", "state": "Rajasthan", "agency": "RSPCB"},
    "Pratap Nagar Bhilwara RSPCB": {"city": "Bhilwara", "state": "Rajasthan", "agency": "RSPCB"},
    "Rajlaxmi Nagar Jhalawar RSPCB": {"city": "Jhalawar", "state": "Rajasthan", "agency": "RSPCB"},
    "Ramteerth Nagar Belgaum KSPCB": {"city": "Belgaum", "state": "Karnataka", "agency": "KSPCB"},
    "Sahu Nagar Sawai Madhopur RSPCB": {"city": "Sawai Madhopur", "state": "Rajasthan", "agency": "RSPCB"},
    "Sanjay Nagar Ghaziabad UPPCB": {"city": "Ghaziabad", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Sardar Patel Nagar Dhanbad JSPCB": {"city": "Dhanbad", "state": "Jharkhand", "agency": "JSPCB"},
    "Shasthri Nagar Ratlam IPCA Lab": {"city": "Ratlam", "state": "Madhya Pradesh", "agency": "IPCA Lab"},
    "Shastri Nagar Chittorgarh RSPCB": {"city": "Chittorgarh", "state": "Rajasthan", "agency": "RSPCB"},
    "Shastri Nagar Jaipur RSPCB": {"city": "Jaipur", "state": "Rajasthan", "agency": "RSPCB"},
    "Shastri Nagar Tonk RSPCB": {"city": "Tonk", "state": "Rajasthan", "agency": "RSPCB"},
    "Shivaji Nagar Jhansi UPPCB": {"city": "Jhansi", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Shivaji Nagar Rishikesh UKPCB": {"city": "Rishikesh", "state": "Uttarakhand", "agency": "UKPCB"},
    "Sidhi Vinayak Nagar Ulhasnagar MPCB": {"city": "Ulhasnagar", "state": "Maharashtra", "agency": "MPCB"},
    "Sneh Nagar Nanded MPCB": {"city": "Nanded", "state": "Maharashtra", "agency": "MPCB"},
    "T T Nagar Bhopal MPPCB": {"city": "Bhopal", "state": "Madhya Pradesh", "agency": "MPPCB"},
    "Transport Nagar Moradabad UPPCB": {"city": "Moradabad", "state": "Uttar Pradesh", "agency": "UPPCB"},
    "Urja Nagar Korba CECB": {"city": "Korba", "state": "Chhattisgarh", "agency": "CECB"},
}


def normalize_station_name(name: str) -> str:
    """Normalize station name by trimming whitespace and normalizing internal spaces."""
    if not isinstance(name, str):
        return ""
    # Strip leading/trailing whitespace and collapse multiple spaces
    normalized = re.sub(r"\s+", " ", name.strip())
    return normalized


def resolve_station(
    source_id: str,
    source_name: str,
    source_dataset: str = "",
) -> Dict[str, Any]:
    """Deterministically resolves a source station identity to its canonical identity.

    Returns a structured dictionary with canonical metadata, status, confidence, and audit trail.
    """
    clean_id = str(source_id).strip()
    clean_name = normalize_station_name(source_name)

    # 1. Check out-of-region multiplexed stations first
    if clean_id == "site_5046" and clean_name in OUT_OF_REGION_5046:
        meta = OUT_OF_REGION_5046[clean_name]
        return {
            "canonical_station_id": "UNMAPPED",
            "canonical_station_name": "UNMAPPED",
            "canonical_city": meta["city"],
            "canonical_state": meta["state"],
            "latitude": None,
            "longitude": None,
            "mapping_status": "UNMAPPED",
            "mapping_confidence": "NONE",
            "mapping_reason": (
                f"Out-of-region station ({clean_name}) multiplexed under site_5046 in historical data. "
                f"Located in {meta['city']}, {meta['state']} ({meta['agency']}). "
                "Excluded from North India regional analysis to preserve geographical accuracy."
            ),
            "verification_source": f"CPCB {meta['agency']} State Registry",
        }

    # 2. Check explicit historical disambiguation map
    tuple_key = (clean_id, clean_name)
    if tuple_key in HISTORICAL_DISAMBIGUATION:
        mapping = HISTORICAL_DISAMBIGUATION[tuple_key]
        canon_id = mapping["canonical_id"]
        meta = VERIFIED_STATION_METADATA[canon_id]
        return {
            "canonical_station_id": canon_id,
            "canonical_station_name": meta["name"],
            "canonical_city": meta["city"],
            "canonical_state": meta["state"],
            "latitude": meta["lat"],
            "longitude": meta["lng"],
            "mapping_status": mapping["status"],
            "mapping_confidence": mapping["confidence"],
            "mapping_reason": mapping["reason"],
            "verification_source": "CPCB Official CAAQM Registry / OSM Geocoder",
        }

    # 3. Direct match by Station ID in canonical registry
    if clean_id in VERIFIED_STATION_METADATA:
        meta = VERIFIED_STATION_METADATA[clean_id]
        return {
            "canonical_station_id": clean_id,
            "canonical_station_name": meta["name"],
            "canonical_city": meta["city"],
            "canonical_state": meta["state"],
            "latitude": meta["lat"],
            "longitude": meta["lng"],
            "mapping_status": "VERIFIED",
            "mapping_confidence": "HIGH",
            "mapping_reason": f"Direct 1:1 match with CPCB canonical station registry for ID '{clean_id}'",
            "verification_source": "CPCB Official CAAQM Registry / OSM Geocoder",
        }

    # 4. Fallback: Unmapped station
    return {
        "canonical_station_id": "UNMAPPED",
        "canonical_station_name": "UNMAPPED",
        "canonical_city": "UNMAPPED",
        "canonical_state": "UNMAPPED",
        "latitude": None,
        "longitude": None,
        "mapping_status": "UNMAPPED",
        "mapping_confidence": "NONE",
        "mapping_reason": f"No canonical identity found for ID '{clean_id}' and Name '{clean_name}'",
        "verification_source": "Unverified",
    }


def apply_station_crosswalk(
    df: pd.DataFrame,
    id_col: str = "Station ID",
    name_col: str = "Station Name",
    dataset_name: str = "",
) -> pd.DataFrame:
    """Applies canonical station mapping to a DataFrame without modifying original columns.

    Appends:
    - Canonical_Station_ID
    - Canonical_Station_Name
    - Canonical_City
    - Canonical_State
    - Latitude
    - Longitude
    - Mapping_Status
    - Mapping_Confidence
    """
    out = df.copy()

    # Pre-extract unique tuples to resolve efficiently
    tuples = out[[id_col, name_col]].drop_duplicates()
    resolved_rows = []
    for _, r in tuples.iterrows():
        sid = r[id_col]
        sname = r[name_col]
        res = resolve_station(sid, sname, dataset_name)
        resolved_rows.append({
            id_col: sid,
            name_col: sname,
            "Canonical_Station_ID": res["canonical_station_id"],
            "Canonical_Station_Name": res["canonical_station_name"],
            "Canonical_City": res["canonical_city"],
            "Canonical_State": res["canonical_state"],
            "Latitude": res["latitude"],
            "Longitude": res["longitude"],
            "Mapping_Status": res["mapping_status"],
            "Mapping_Confidence": res["mapping_confidence"],
        })

    resolved_df = pd.DataFrame(resolved_rows)
    return out.merge(resolved_df, on=[id_col, name_col], how="left")

