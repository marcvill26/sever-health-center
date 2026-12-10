servers = []


def clear_servers():
    servers.clear()


def get_servers():
    return servers


def create_server(server):
    server_data = server.model_dump()
    server_data["id"] = len(servers) + 1
    servers.append(server_data)

    return server_data