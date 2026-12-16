from random import SystemRandom
import string
from django.utils.text import slugify

def random_letter(q=5):
    return ''.join(SystemRandom().choices(
        string.ascii_lowercase + string.digits, k=q
    ))
    
def new_slugify(text, k=5):
    return slugify(text) + '-' + random_letter(k) 