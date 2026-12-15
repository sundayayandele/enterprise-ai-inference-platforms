package inference
import rego.v1
test_private_allowed if {
  allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private"}
}
test_external_denied if {
  not allow with input as {"authenticated":true,"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"external"}
}
test_missing_identity_denied if {
  not allow with input as {"tenant":"finance","classification":"confidential","model":"enterprise-finance","destination":"private"}
}
