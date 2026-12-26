def may_review(principal, now):
    tenant, role = principal
    return tenant == "north" and role == "staff" and now < 60

print(may_review(("north", "staff"), 59))
print(may_review(("north", "staff"), 60))
print(may_review(("north", "reader"), 59))
