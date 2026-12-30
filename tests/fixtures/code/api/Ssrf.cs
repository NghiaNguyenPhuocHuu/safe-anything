await http.GetStringAsync(Request.Query["u"]);
await http.GetAsync(Request.QueryString["u"]);
await http.GetStringAsync("https://example.com");
