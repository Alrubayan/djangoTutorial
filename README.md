djangoTutorial


### Setup
* install required packages
```shell
pip install Django
```

* then, create a project with `django-admin`
```shell
django-admin startproject <project-name>
```

* you can run the server with
```shell
python manage.py runserver
```

* create an app using the command
```shell
python manage.py startapp <app-name>
```

* create a templates folder inside the app, then inside it create the `index.html` template.

* inside the `settings.py` add the app in the `INSTALLED_APPS` list, then run the command
```shell
python manage.py migrate
```


#### create a Table Model
in `models.py` and add the table as a class e.g. `days` or `names`
```python
from django.db import models
class Days(models.Model):
	day = models.CharField(max_length=15)
```

to create the table after that, you'll need to run the following commands
```shell
python manage.py makemigrations <app-name>
python manage.py migrate
```


