# bash baja.sh nombre id expira firma  → flow/nombre.jpg (URL firmada de Flow)
curl -s -o "$1.jpg" -w "$1 %{http_code} %{size_download}\n" "https://flow-content.google/image/$2?Expires=$3&KeyName=labs-flow-prod-cdn-key&Signature=$4"
