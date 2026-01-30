# araceli-serving
![](https://img.shields.io/badge/version-v0.0.0-blue.svg?style=for-the)

![](https://img.shields.io/badge/version_cookiecutter--edo-v5.16.2-blue.svg?style=for-the-badge)

![](https://img.shields.io/badge/python-3.11_|_3.12-green.svg?style=for-the-badge)

[![Docs](https://img.shields.io/badge/docs-confluence-013A97)]()

## 1. How to run it
The following line mof code runs the BentoML service locally:

```bash 
bentoml serve src/edo/araceli_serving/bentoml_app.py:ModelService
```

After that, we created the predict.py script to send request to the API endpoint:

```bash
python src/edo/araceli_serving/predict.py
```
The thing is that in the script we are pointing to the localhost, not a public service. So, we will create a public one.
In order to create the public host, first we created the mentoml.yaml, there we point the service, the files and packages that we 
wanna store. This, after running the command

```bash
bentoml build .
```

Will create a file with everything that bentoml needs for later creating a docker image. These files are stored in

```bash
/Users/araceli.aznar/bentoml/bentos 
```
After that, we need to install Heroku 

```bash
brew install heroku/brew/heroku
```
Then, we login in heroku
```bash
