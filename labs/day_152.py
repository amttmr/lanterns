for alive, db, loaded in [(True, False, True), (True, True, True)]:
    print("live", int(alive), "ready", int(alive and db and loaded))
