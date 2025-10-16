@echo off
SETLOCAL
SET initial_dir=%CD%

IF EXIST ".\test\" (
    echo Changing directory to: ".\test"
    cd "test"
)

echo [32m
echo Test: deps of io.micrometer:micrometer-observation [0m
..\dist\packgraph.exe test5\config1.json

echo [32m
echo Test: ascii_tree of deps of io.micrometer:micrometer-observation [0m
..\dist\packgraph.exe test5\config2.json

echo [32m
echo Test: deps of org.springframework.cloud:spring-cloud-starter-gateway filtered by "boot" [0m
..\dist\packgraph.exe test5\config3.json

echo [32m
echo Test: deps of org.apache.commons:commons-lang3 filtered by "jupiter" [0m
..\dist\packgraph.exe test5\config4.json

cd %initial_dir%
ENDLOCAL

echo [32m
echo Test completed [0m