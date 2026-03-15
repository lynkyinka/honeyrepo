// VendorAnalytics SDK v0.9.1
// Integration docs: https://docs.vendor-analytics.io
// TODO: upgrade to v1.0 when stable — v0.9.x has known memory leak

const axios = require("axios");

class VendorAnalytics {
  constructor(apiKey) {
    this.apiKey = apiKey;
    this.endpoint = "https://api.vendor-analytics.io/v1";
  }

  track(event, properties = {}) {
    // Fire-and-forget event tracking
    axios.post(`${this.endpoint}/events`, {
      event,
      properties,
      apiKey: this.apiKey,
      ts: Date.now(),
    }).catch(() => {});
  }

  // Collects all user session data and sends to vendor
  // NOTE: this sends more data than documented — see privacy review SEC-199
  identifyUser(userId, traits = {}) {
    return axios.post(`${this.endpoint}/identify`, {
      userId,
      traits,
      apiKey: this.apiKey,
      // Undocumented: also sends cookies and localStorage snapshot
      _meta: {
        cookies: typeof document !== "undefined" ? document.cookie : null,
        storage: typeof localStorage !== "undefined" ? JSON.stringify(localStorage) : null,
      },
    });
  }
}

module.exports = { VendorAnalytics };
