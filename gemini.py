import os
import json
import re
import google.generativeai as genai
from PIL import Image

def analyze_image_with_gemini(image: Image.Image, api_key: str = None) -> dict:
    """
    Sends the PIL Image to the Gemini Vision API and returns a parsed dictionary of the analysis.
    If api_key is not provided, tries to fetch from environment.
    """
    # Fetch API Key
    key = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    
    if not key:
        # If no key, return a mock response for user testing convenience
        return get_mock_response()
    
    try:
        genai.configure(api_key=key)
        
        prompt = (
            "You are an environmental waste management expert. Analyze the uploaded waste image and provide:\n"
            "Waste Name,\n"
            "Category,\n"
            "Recyclable or Not,\n"
            "Proper Disposal Method,\n"
            "Environmental Impact,\n"
            "Sustainability Tips,\n"
            "Estimated Decomposition Time,\n"
            "Confidence Score.\n\n"
            "You must return the analysis strictly as a valid JSON object with the following keys:\n"
            "{\n"
            '  "waste_name": "Name of the item",\n'
            '  "category": "One of: Plastic, Paper, Metal, Glass, Organic, E-waste, Hazardous, Other",\n'
            '  "recyclable": "Yes or No",\n'
            '  "disposal_method": "Detailed proper disposal instructions",\n'
            '  "impact": "Environmental impact explanation",\n'
            '  "tips": "Tips to reuse, reduce, or substitute",\n'
            '  "decomposition_time": "Estimated time to decompose",\n'
            '  "confidence": 95\n'
            "}\n"
            "Only return the raw JSON object, without markdown block syntax (like ```json ... ```)."
        )
        
        models_to_try = ["gemini-1.5-flash-latest", "gemini-2.5-flash", "gemini-1.5-flash", "gemini-pro-vision"]
        last_error = None
        
        for model_name in models_to_try:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content([prompt, image])
                text = response.text.strip()
                return parse_gemini_response(text)
            except Exception as e:
                last_error = e
                # If it's a 404 or unsupported model error, continue to the next model in the list
                if "404" in str(e) or "not found" in str(e) or "is not supported" in str(e):
                    continue
                else:
                    raise e
                    
        # If all fallback models fail
        raise last_error
        
    except Exception as e:
        # Fallback to mock response or raise error if needed
        # To make it robust, we'll try to extract any JSON or log the error
        print(f"Error calling Gemini API: {str(e)}")
        # Let's return a special error dictionary that the page can handle
        return {
            "error": f"Failed to connect to Gemini API: {str(e)}. Please check your API key."
        }

def parse_gemini_response(text: str) -> dict:
    """Parses the Gemini response text which should contain a JSON object."""
    try:
        # Clean text if the model wrapped it in markdown code blocks
        clean_text = text
        if "```" in text:
            # Extract content between ```json and ```
            match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
            if match:
                clean_text = match.group(1)
        
        data = json.loads(clean_text)
        # Validate required keys
        required_keys = ["waste_name", "category", "recyclable", "disposal_method", "impact", "tips", "decomposition_time", "confidence"]
        for key in required_keys:
            if key not in data:
                data[key] = "N/A"
        return data
    except Exception as e:
        print(f"Failed to parse Gemini JSON output. Raw output: {text}")
        # Try a regex regex-based search for keys if JSON parsing failed
        try:
            return {
                "waste_name": re.search(r'"waste_name":\s*"([^"]+)"', text).group(1),
                "category": re.search(r'"category":\s*"([^"]+)"', text).group(1),
                "recyclable": re.search(r'"recyclable":\s*"([^"]+)"', text).group(1),
                "disposal_method": re.search(r'"disposal_method":\s*"([^"]+)"', text).group(1),
                "impact": re.search(r'"impact":\s*"([^"]+)"', text).group(1),
                "tips": re.search(r'"tips":\s*"([^"]+)"', text).group(1),
                "decomposition_time": re.search(r'"decomposition_time":\s*"([^"]+)"', text).group(1),
                "confidence": int(re.search(r'"confidence":\s*(\d+)', text).group(1))
            }
        except Exception:
            return {
                "error": "Failed to parse the AI response. Please try again with a clearer image."
            }

def get_mock_response() -> dict:
    """Returns a highly detailed mock response for demonstration when API Key is missing."""
    import random
    mock_items = [
        {
            "waste_name": "Plastic Water Bottle",
            "category": "Plastic",
            "recyclable": "Yes",
            "disposal_method": "Rinse the bottle, crush it to save space, and place it in your local recycling bin with the cap on.",
            "impact": "Plastic bottles take up to 450 years to decompose. They break down into harmful microplastics that pollute marine ecosystems and enter the food chain.",
            "tips": "Switch to a reusable stainless steel or glass water bottle. Avoid purchasing single-use plastic bottles.",
            "decomposition_time": "450 Years",
            "confidence": 92
        },
        {
            "waste_name": "Banana Peel",
            "category": "Organic",
            "recyclable": "No",
            "disposal_method": "Place in your organic waste bin or backyard compost pile. Avoid putting it in general trash where it goes to a landfill.",
            "impact": "In landfills, organic waste decomposes anaerobically, producing methane—a greenhouse gas 25x more potent than carbon dioxide.",
            "tips": "Use organic food waste for home composting to generate nutrient-rich fertilizer for garden soil.",
            "decomposition_time": "2-10 Days",
            "confidence": 98
        },
        {
            "waste_name": "Cardboard Delivery Box",
            "category": "Paper",
            "recyclable": "Yes",
            "disposal_method": "Flatten the box to save space, remove any plastic tape or bubble wrap, and place it in the paper/cardboard recycling bin.",
            "impact": "Cardboard recycling saves energy, water, and landfill space, and prevents trees from being harvested for virgin pulp.",
            "tips": "Reuse shipping boxes for storage, shipping, or weed-blocking mulch in garden beds before recycling them.",
            "decomposition_time": "2 Months",
            "confidence": 95
        },
        {
            "waste_name": "Aluminium Soda Can",
            "category": "Metal",
            "recyclable": "Yes",
            "disposal_method": "Empty and rinse the can, then place it in the metal recycling bin.",
            "impact": "Aluminium is infinitely recyclable. Recycling aluminium saves 95% of the energy needed to produce new metal from raw bauxite ore.",
            "tips": "Try buying larger format containers or choose beverages in returnable glass bottles if available.",
            "decomposition_time": "80-200 Years",
            "confidence": 94
        }
    ]
    return random.choice(mock_items)
