# remedy.py

remedy_mapping = {
    "Corn___Common_Rust": "Use resistant hybrid varieties and apply fungicides like Mancozeb if needed.",
    "Corn___Gray_Leaf_Spot": "Practice crop rotation and use fungicides such as Azoxystrobin or Mancozeb.",
    "Corn___Healthy": "No disease detected. Keep monitoring regularly.",
    "Corn___Northern_Leaf_Blight": "Use resistant hybrids and fungicides such as Propiconazole.",
    "Potato___Early_Blight": "Use certified seeds and spray fungicides like Chlorothalonil.",
    "Potato___Healthy": "No disease detected. Keep following good agricultural practices.",
    "Potato___Late_Blight": "Apply protective fungicides like Metalaxyl before rains.",
    "Rice___Brown_Spot": "Improve soil fertility and use fungicides like Carbendazim.",
    "Rice___Healthy": "No disease detected. Maintain proper water management.",
    "Rice___Leaf_Blast": "Avoid excess nitrogen and apply Tricyclazole fungicide.",
    "Rice___Neck_Blast": "Use blast-resistant varieties and apply fungicides early.",
    "Sugarcane_Bacterial Blight": "Use clean planting material and treat with copper oxychloride.",
    "Sugarcane_Healthy": "No disease detected. Maintain field hygiene.",
    "Sugarcane_Red Rot": "Avoid waterlogging and use resistant varieties.",
    "Wheat___Brown_Rust": "Spray Propiconazole or Mancozeb and grow resistant varieties.",
    "Wheat___Healthy": "No disease detected. Ensure regular inspection.",
    "Wheat___Yellow_Rust": "Use resistant varieties and apply fungicides like Hexaconazole."
}


def get_remedy(disease_name: str) -> str:
    """Return remedy for the given disease name (case-insensitive)."""
    disease_name = disease_name.strip().lower()
    for key, remedy in remedy_mapping.items():
        if key.lower() in disease_name:
            return remedy
    return "No specific remedy found for this disease. Please consult your local agricultural expert."
