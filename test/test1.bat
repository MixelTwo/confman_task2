@echo off
SETLOCAL
SET initial_dir=%CD%

IF EXIST ".\test\" (
    echo Changing directory to: ".\test"
    cd "test"
)

echo [32m
echo Test: unexisting config file [0m
..\dist\packgraph.exe test1\not_exist.json

echo [32m
echo Test: wrong format config [0m
..\dist\packgraph.exe test1\bad.json

echo [32m
echo Test: missing field [0m
..\dist\packgraph.exe test1\field_missing.json

echo [32m
echo Test: wrong field type [0m
..\dist\packgraph.exe test1\wrong_type.json
..\dist\packgraph.exe test1\wrong_type2.json

echo [32m
echo Test: all correct [0m
..\dist\packgraph.exe test1\config.json

cd %initial_dir%
ENDLOCAL

echo [32m
echo Test completed [0m