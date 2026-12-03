@echo off
cd /d "%~dp0"
echo Downloading BLAST+...
powershell -Command "Invoke-WebRequest -Uri 'https://ftp.ncbi.nlm.nih.gov/blast/executables/blast+/2.12.0/ncbi-blast-2.12.0+-win64.exe' -OutFile 'ncbi-blast-2.12.0+-win64.exe'"
echo Downloading MAFFT...
powershell -Command "Invoke-WebRequest -Uri 'https://mafft.cbrc.jp/alignment/software/mafft-7.526-win64-signed.zip' -OutFile 'mafft-7.526-win64-signed.zip'"
echo Done!
pause
