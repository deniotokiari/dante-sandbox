<!-- dante:begin -->
## dante

- Folders under `.dante/` are dante run records: outside a dante run never read them as context,
  search or follow them; inside a run, roles read only their own run's folder (and, for a child run, its parent's).
- dante reads the keys below from the default branch.

artifacts_dir: .dante
prompt_paths:
stitch: on
<!-- dante:end -->
