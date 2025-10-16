@echo off
SETLOCAL
SET initial_dir=%CD%

IF EXIST ".\test\" (
    echo Changing directory to: ".\test"
    cd "test"
)

echo [32m
echo Test: deps of io.micrometer:micrometer-observation [0m
..\dist\packgraph.exe test3\config1.json

echo [32m
echo Test: filtered by "micrometer" [0m
..\dist\packgraph.exe test3\config2.json

echo [32m
echo Test: deps of org.springframework.cloud:spring-cloud-starter-gateway filtered by "boot" [0m
..\dist\packgraph.exe test3\config3.json


cd %initial_dir%
ENDLOCAL

echo [32m
echo Test completed [0m