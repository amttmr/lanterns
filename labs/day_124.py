def permits(claims):
    return (claims.get("aud") == "catalog"
            and "policy:read" in claims.get("scopes", []))

for service in ["catalog", "other"]:
    print(permits({"aud": service, "scopes": ["policy:read"]}))
