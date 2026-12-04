@echo off
setlocal

if exist ".env.local" (
  for /f "usebackq eol=# tokens=1,* delims==" %%A in (".env.local") do (
    if not "%%A"=="" set "%%A=%%B"
  )
)

if not defined CATALOG_INITIALIZER_ENABLED set "CATALOG_INITIALIZER_ENABLED=true"
if not defined FLYWAY_ENABLED set "FLYWAY_ENABLED=true"
if not defined DDL_AUTO set "DDL_AUTO=validate"

set "JAVA_HOME=E:\Apache NetBeans\jdk"
set "PATH=%JAVA_HOME%\bin;%PATH%"

call mvnw.cmd spring-boot:run
