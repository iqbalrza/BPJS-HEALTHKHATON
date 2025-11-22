from models import FamilyMember, RAGDocument
from typing import List, Dict


# ============================================
# FAMILY CONTEXT MEMORY DATABASE (Simulated)
# ============================================

FAMILY_MEMORY_DB: Dict[str, List[FamilyMember]] = {
    "user123": [
        {
            "member_id": "member001",
            "name": "Ahmad Wijaya",
            "relationship": "self",
            "age": 45,
            "medical_conditions": ["Diabetes Type 2", "Hypertension"],
            "medications": ["Metformin 500mg", "Amlodipine 5mg"],
            "allergies": ["Penicillin"],
            "last_visit": "2025-10-15"
        },
        {
            "member_id": "member002",
            "name": "Siti Wijaya",
            "relationship": "spouse",
            "age": 42,
            "medical_conditions": ["Asthma"],
            "medications": ["Salbutamol inhaler"],
            "allergies": [],
            "last_visit": "2025-11-01"
        },
        {
            "member_id": "member003",
            "name": "Budi Wijaya",
            "relationship": "child",
            "age": 12,
            "medical_conditions": [],
            "medications": [],
            "allergies": ["Shellfish"],
            "last_visit": "2025-09-20"
        }
    ]
}


# ============================================
# JKN RULES & REGULATIONS DATABASE (RAG)
# ============================================

JKN_KNOWLEDGE_BASE: List[RAGDocument] = [
    {
        "doc_id": "jkn001",
        "title": "Prosedur Rujukan Faskes Tingkat Pertama ke FKRTL",
        "content": """
        Peserta JKN yang memerlukan pelayanan kesehatan spesialistik harus melalui rujukan dari Faskes Tingkat Pertama (Puskesmas/Klinik).
        Rujukan diberikan jika kondisi tidak dapat ditangani di Faskes Tingkat Pertama.
        Rujukan berlaku maksimal 3 bulan dan dapat diperpanjang.
        Peserta harus membawa kartu JKN dan surat rujukan saat berkunjung ke FKRTL.
        """,
        "category": "jkn_regulation",
        "relevance_score": None
    },
    {
        "doc_id": "jkn002",
        "title": "Manfaat Pelayanan Kesehatan JKN",
        "content": """
        JKN menanggung:
        - Konsultasi dan pemeriksaan dokter
        - Obat sesuai formularium nasional
        - Tindakan medis non-bedah dan bedah sesuai indikasi medis
        - Rawat inap kelas sesuai hak peserta
        - Pemeriksaan penunjang diagnostik
        - Pelayanan gawat darurat
        
        Tidak ditanggung:
        - Pelayanan kosmetik
        - General check-up tanpa indikasi medis
        - Obat di luar formularium tanpa persetujuan
        """,
        "category": "jkn_regulation",
        "relevance_score": None
    },
    {
        "doc_id": "jkn003",
        "title": "Tata Cara Klaim dan Reimbursement JKN",
        "content": """
        Klaim JKN diajukan oleh fasilitas kesehatan ke BPJS Kesehatan.
        Reimbursement untuk peserta berlaku jika:
        1. Kondisi gawat darurat di faskes non-rujukan
        2. Peserta berada di luar wilayah kartu JKN
        3. Faskes rujukan penuh/tidak tersedia
        
        Dokumen yang diperlukan:
        - Kartu JKN
        - Surat Eligibilitas Peserta (SEP)
        - Kuitansi pembayaran asli
        - Resume medis
        - Hasil pemeriksaan penunjang
        
        Pengajuan maksimal 3 bulan setelah pelayanan.
        """,
        "category": "jkn_regulation",
        "relevance_score": None
    },
    {
        "doc_id": "jkn004",
        "title": "Pelayanan Obat dan Formularium Nasional",
        "content": """
        BPJS Kesehatan menjamin obat sesuai Formularium Nasional.
        Jika obat di luar formularium diperlukan, dokter harus mengajukan permohonan khusus.
        Obat generik diprioritaskan untuk efisiensi biaya.
        Peserta dapat menebus obat di apotek jejaring BPJS dengan resep dokter.
        Obat kronis (diabetes, hipertensi, dll) dapat diresepkan untuk 30 hari.
        """,
        "category": "jkn_regulation",
        "relevance_score": None
    },
    {
        "doc_id": "med001",
        "title": "Pengelolaan Diabetes Type 2",
        "content": """
        Diabetes Type 2 memerlukan manajemen komprehensif:
        - Kontrol gula darah rutin (HbA1c setiap 3 bulan)
        - Obat anti-diabetes (Metformin lini pertama)
        - Diet rendah gula dan karbohidrat kompleks
        - Olahraga teratur minimal 150 menit/minggu
        - Monitoring komplikasi (mata, ginjal, kaki)
        - Edukasi gaya hidup sehat
        """,
        "category": "medical_guideline",
        "relevance_score": None
    },
    {
        "doc_id": "med002",
        "title": "Manajemen Hipertensi",
        "content": """
        Hipertensi memerlukan kontrol tekanan darah target <140/90 mmHg:
        - Obat antihipertensi sesuai profil pasien
        - Diet rendah garam (<5g/hari)
        - Kontrol berat badan
        - Aktivitas fisik teratur
        - Hindari rokok dan alkohol
        - Monitoring rutin setiap bulan
        """,
        "category": "medical_guideline",
        "relevance_score": None
    }
]


def get_family_context(user_id: str) -> List[FamilyMember]:
    """Retrieve family context from memory"""
    return FAMILY_MEMORY_DB.get(user_id, [])


def search_jkn_knowledge(query: str, top_k: int = 3) -> List[RAGDocument]:
    """Simple keyword-based RAG search"""
    query_lower = query.lower()
    
    # Simple keyword matching (in production, use embeddings)
    results = []
    for doc in JKN_KNOWLEDGE_BASE:
        score = 0.0
        content_lower = (doc["title"] + " " + doc["content"]).lower()
        
        # Keyword matching
        keywords = query_lower.split()
        for keyword in keywords:
            if keyword in content_lower:
                score += 1.0
        
        if score > 0:
            doc_copy = doc.copy()
            doc_copy["relevance_score"] = score
            results.append(doc_copy)
    
    # Sort by relevance and return top_k
    results.sort(key=lambda x: x["relevance_score"], reverse=True)
    return results[:top_k]
