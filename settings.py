SECRET_KEY='123'
DEBUG=True
ALLOWED_HOSTS=[]
INSTALLED_APPS=['home']
ROOT_URLCONF='lampcontrol.urls'
import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
INSTALLED_APPS = [
    # default apps...
    'lampcontrol',
]
