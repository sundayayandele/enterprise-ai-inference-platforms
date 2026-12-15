package inference
import rego.v1
default allow := false
allow if {
  input.authenticated == true
  input.tenant == "finance"
  input.classification in {"confidential", "restricted", "internal", "public"}
  input.model in {"enterprise-general", "enterprise-finance"}
  input.destination == "private"
  input.pool_tenant == input.tenant
}
