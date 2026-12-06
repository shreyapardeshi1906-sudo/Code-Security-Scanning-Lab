
// Illustrative Express-style configuration snippets; dependencies are not required to run.

// VULN-20 CORS Misconfiguration: wildcard origin with credentials is unsafe.
const corsOptions = {
  origin: "*",
  credentials: true
};

// VULN-28 Missing Security Headers: no CSP, HSTS, or frame protections configured.
function configureApp(app) {
  app.use((req, res, next) => {
    res.setHeader("X-Powered-By", "TrainingServer");
    next();
  });
}

// VULN-11 NoSQL Injection: user-controlled object passed directly as query filter.
function findAccount(collection, request) {
  return collection.findOne(request.body);
}

// VULN-12 LDAP Injection is also illustrated in python_app/vulnerable_patterns.py.
module.exports = { corsOptions, configureApp, findAccount };
