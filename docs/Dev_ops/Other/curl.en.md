# curl

curl (Client URL) is one of the most powerful and essential command-line tools for any developer or system administrator. It lets you send data to a server and receive data from it, directly from the terminal.

If Nginx shows you 503 Service Unavailable, curl is your first "diagnostic tool" for finding out where the connection breaks.

## 1. Why do we need curl in our GIS stack?

In our environment (Fedora, Podman, GeoServer), curl helps us see "from the inside" what the browser cannot show us:

- **Checking GeoServer:** is Tomcat running at all?
- **API requests:** requesting tiles from MapProxy for testing.
- **Viewing headers:** checking exactly those CSP or CORS headers that block your authentication.

## 2. Practical use in our network

Here are concrete commands you can use right away:

### a) Checking whether GeoServer is alive (diagnosing a 503)

If Nginx returns a 503, run this on the server:

```bash
curl -I http://127.0.0.1:8080/geoserver/web/
```

- If you get `HTTP/1.1 200 OK`, GeoServer is running and the problem is in the Nginx configuration.
- If you get `Connection refused`, GeoServer (Tomcat) is down.

### b) Checking headers in detail (for an authentication problem)

Want to know what the server sends you as its CSP?

```bash
curl -v https://10.116.12.45/geoserver/j_spring_security_check
```

The `-v` (verbose) mode shows you the whole "conversation" between the server and the client. Here you will see whether the `form-action` rule you wrote is really being added.

### c) Checking MapProxy

Is the MapProxy service running?

```bash
curl "http://127.0.0.1:8011/service?REQUEST=GetCapabilities&SERVICE=WMS"
```

## 3. curl on Fedora and in Podman

When you move to Fedora, curl becomes your right hand:

- **Connections between containers:** you can enter the Caddy container and from there "connect" (curl) to the GeoServer container, to make sure the internal network works.
- **Automation:** you can write a small script that periodically checks with curl that the map is working and notifies you if something is wrong.
