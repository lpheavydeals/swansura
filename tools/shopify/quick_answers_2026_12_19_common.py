"""Shared banned-word check for the quick-answer generators."""
import re
BANNED = re.compile(r"long[- ]lasting|all day|hours|projection|sillage|best|perfect|luxur|£|\bheal|brighten|anti-|acne|repair|wrinkle|dark spot|pigment|tan\b|glow|clinically|guarantee", re.I)
