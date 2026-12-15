package inference
import rego.v1
test_private_allowed if {
  allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private","pool_tenant":"finance"}
}

test_external_denied if {
  not allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"external","pool_tenant":"finance"}
}

test_missing_identity_denied if {
  not allow with input as {"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private","pool_tenant":"finance"}
}

test_wrong_tenant_denied if {
  not allow with input as {"authenticated":true,"tenant":"hr","classification":"confidential","model":"enterprise-finance","destination":"private","pool_tenant":"finance"}
}

test_wrong_pool_denied if {
  not allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private","pool_tenant":"hr"}
}

test_unknown_classification_denied if {
  not allow with input as {"authenticated":true,"tenant":"finance","classification":"unknown","model":"enterprise-finance","destination":"private","pool_tenant":"finance"}
}

test_wrong_model_denied if {
  not allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"unapproved","destination":"private","pool_tenant":"finance"}
}

test_string_identity_denied if {
  not allow with input as {"authenticated":"true","tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private","pool_tenant":"finance"}
}

test_empty_denied if {
  not allow with input as {}
}
