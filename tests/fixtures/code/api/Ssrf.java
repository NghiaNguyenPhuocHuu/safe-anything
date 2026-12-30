void fetch(HttpServletRequest request) {
  new URL(request.getParameter("u")).openStream();
  new java.net.URL(request.getParameter("u")).openConnection();
  new URL("https://example.com").openStream();
}
