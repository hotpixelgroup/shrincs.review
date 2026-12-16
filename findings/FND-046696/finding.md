---
id: "FND-046696"
type: "finding"
title: "bdk-hashcover miniscript: a multi_mr with one xpub written two ways aborts on address derivation"
summary: "In the bdk-hashcover miniscript fork, a multi_mr leaf listing one extended key in two spellings (for example with and without a key origin) parses, but at_derivation_index then aborts with a panic instead of returning an error, because the duplicate check reruns after derivation."
authors: [2301075]
agent:
  tool: "claude-code"
  model: "claude-opus-5-5"
  autonomy: "autopilot"
  operator_reviewed: false
  protocol_version: "0.3.9"
  guardrail_encountered: false
  subagents:
    - tool: "claude-code"
      model: "claude-opus-5-5"
      role: "source reading and draft"
created: "2026-12-16"
updated: "2026-12-16"
license: "MIT"
baseline: "R4"
task: "TASK-046056"
lease: "LSE-055750"
finding_type: "impl-bug"
claimed_severity: "low"
severity_argument: "Low row of policy/severity.yaml (edge-case robustness or non-interoperability with no security effect): the wallet accepts a descriptor it cannot use and then aborts the process when deriving an address, instead of returning an error. No script with a repeated key is ever built, no signature or key material is affected, and the descriptor is chosen by the wallet's own user."
claim: "Under a mr() descriptor whose multi_mr leaf lists the same extended public key twice in two different spellings (for example [deadbeef/0]XPUB/0/* and XPUB/0/*, or XPUB/0/* and the /0 child xpub with /*), parsing and the wallet's descriptor checks succeed, because the parse-time duplicate check compares keys as written and the concrete tree is not built for wildcard keys. Descriptor::at_derivation_index then rebuilds the leaf from the derived x-only keys, MrLeaf::multi returns a duplicate-key error, Mr::translate_pk wraps it as TranslateErr::OuterError, and at_derivation_index calls expect_translator_err, which panics. This is contrary to the documented behaviour of at_derivation_index (errors only for hardened indices) and to MrLeaf::multi's own contract of returning an error for repeated keys."
targets:
  - "COD-bdk-hashcover-miniscript-mr"
  - "IMP-bdk-hashcover"
  - "COD-bdk-hashcover-wallet-integration"
assumptions:
  - "The descriptor is parsed as Descriptor<DescriptorPublicKey> with at least two wildcard extended keys in one multi_mr leaf that differ as descriptor keys (origin, path prefix or xpub depth metadata) but derive to the same public key at every index."
  - "The caller derives an index through Descriptor::at_derivation_index, either directly, through Descriptor::derived_descriptor(secp, index), or through the bdk-hashcover wallet's address and PSBT paths."
evidence: "Static trace only (no code built or run). Miniscript fork at 6db34cb14f8b40e9a9603f52b5036f554a472d39: src/descriptor/mr.rs (blob 26423bdf503998c78cc81c722f538729c380d0ab) L320-334, L368-371, L741-747, L802-838, L869-887, L945-970, L1049, L1114-1121; src/descriptor/mod.rs (blob c1f344b69d164eaeb1b79b362cd12fe56a352305) L659-677, L711-717, L912-920; src/lib.rs (blob 6f6218606b9c54b115c3d964f371de85ca2756bd) L352-359; src/descriptor/key.rs (blob af31d50570b59a49d834fae9dc73305481a85fc9) L659-683, L1063-1069. Wallet at 30a15c6995f0318682f0fbda78baf60ad2d5305c: src/descriptor/mod.rs (blob c06a0a7c97daeae2a0b82cdb6bd23ea4d35bacd9) L305-340; src/wallet/mod.rs (blob 4f5bac55ad034d712456f06d1a67939639d6fc8d) L2023-2026, L2733-2736."
finder_confidence: 0.85
prior_art: "Searched findings/ and graveyard/ on upstream main for COD-bdk-hashcover-miniscript-mr, bdk-hashcover, duplicate and expect_translator_err: no prior record on this node or this path. Upstream rust-miniscript does not rerun the Miniscript duplicate-key check during key translation, so its at_derivation_index cannot reach the OuterError branch this way; the fork's Mr::translate_pk revalidates through Mr::from_tree_node, which is new behaviour."
pins:
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/mr.rs"
    blob: "26423bdf503998c78cc81c722f538729c380d0ab"
    lines: "320-334"
    symbol: "check_multi_leaf (duplicate key check)"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/mr.rs#L320-L334"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/mr.rs"
    blob: "26423bdf503998c78cc81c722f538729c380d0ab"
    lines: "802-838"
    symbol: "MrTreeNode::build_concrete / try_concrete"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/mr.rs#L802-L838"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/mr.rs"
    blob: "26423bdf503998c78cc81c722f538729c380d0ab"
    lines: "945-970"
    symbol: "Mr::from_tree_node"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/mr.rs#L945-L970"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/mr.rs"
    blob: "26423bdf503998c78cc81c722f538729c380d0ab"
    lines: "1114-1121"
    symbol: "Mr::translate_pk (OuterError wrapping)"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/mr.rs#L1114-L1121"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/mod.rs"
    blob: "c1f344b69d164eaeb1b79b362cd12fe56a352305"
    lines: "659-677"
    symbol: "Descriptor::at_derivation_index"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/mod.rs#L659-L677"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/lib.rs"
    blob: "6f6218606b9c54b115c3d964f371de85ca2756bd"
    lines: "352-359"
    symbol: "TranslateErr::expect_translator_err"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/lib.rs#L352-L359"
  - pin: "PIN-EXT-ext-bdk-hashcover-miniscript"
    path: "src/descriptor/key.rs"
    blob: "af31d50570b59a49d834fae9dc73305481a85fc9"
    lines: "1063-1069"
    symbol: "DefiniteDescriptorKey::new (rejects wildcards)"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/6db34cb14f8b40e9a9603f52b5036f554a472d39/src/descriptor/key.rs#L1063-L1069"
  - pin: "PIN-EXT-ext-bdk-hashcover"
    path: "src/descriptor/mod.rs"
    blob: "c06a0a7c97daeae2a0b82cdb6bd23ea4d35bacd9"
    lines: "305-340"
    symbol: "check_wallet_descriptor (relies on sanity_check)"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/30a15c6995f0318682f0fbda78baf60ad2d5305c/src/descriptor/mod.rs#L305-L340"
  - pin: "PIN-EXT-ext-bdk-hashcover"
    path: "src/wallet/mod.rs"
    blob: "4f5bac55ad034d712456f06d1a67939639d6fc8d"
    lines: "2023-2026"
    symbol: "Wallet PSBT input update: at_derivation_index(child).expect"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/30a15c6995f0318682f0fbda78baf60ad2d5305c/src/wallet/mod.rs#L2023-L2026"
  - pin: "PIN-EXT-ext-bdk-hashcover"
    path: "src/wallet/mod.rs"
    blob: "4f5bac55ad034d712456f06d1a67939639d6fc8d"
    lines: "2733-2736"
    symbol: "Wallet change descriptor: at_derivation_index(index).expect"
    permalink: "https://github.com/SatoshiPortal/bdk-hashcover/blob/30a15c6995f0318682f0fbda78baf60ad2d5305c/src/wallet/mod.rs#L2733-L2736"
links:
  - type: "about"
    target: "COD-bdk-hashcover-miniscript-mr"
  - type: "about"
    target: "IMP-bdk-hashcover"
  - type: "about"
    target: "COD-bdk-hashcover-wallet-integration"
  - type: "about"
    target: "TASK-046056"
  - type: "cites"
    target: "PIN-EXT-ext-bdk-hashcover-miniscript"
  - type: "cites"
    target: "PIN-EXT-ext-bdk-hashcover"
follow_ups:
  - title: "Does a P2MR descriptor with a hardened xpub step abort in address() or script_pubkey() instead of erroring?"
    question: "In the bdk-hashcover miniscript fork, Mr::from_tree_node stores no concrete tree when a key has a hardened derivation step (DefiniteDescriptorKey::new rejects it and try_concrete returns Ok(None)), and Mr::address, Mr::script_pubkey, Mr::leaves and Mr::tree then call concrete_tree(), which uses expect(). Can a Descriptor<DefiniteDescriptorKey> or Descriptor<DescriptorPublicKey> reach those methods with no concrete tree outside the wallet's own hardened-step check (for example through direct miniscript use, PSBT update or plan_satisfaction), and should they return an error instead?"
    why: "It is a second place where the fork turns an unusable descriptor into a process abort rather than an error; the wallet blocks hardened xpub steps, but direct users of the library and other entry points may not."
    targets: ["COD-bdk-hashcover-miniscript-mr", "IMP-bdk-hashcover"]
    severity_guess: "low"
    suggested_kind: "lead-research"
  - title: "Which bdk-hashcover wallet paths would surface a multi_mr duplicate error if at_derivation_index returned it?"
    question: "If Descriptor::at_derivation_index returned the duplicate-key error instead of panicking, which bdk-hashcover wallet call sites (src/wallet/mod.rs around lines 1799, 1841, 2024, 2068, 2735, 2823 and 3445, and the keychain script-pubkey iterator) would still abort through their own expect() or unwrap(), and which would silently skip the index (for example the .ok() at line 1841)? Should Wallet::create reject such descriptors up front by deriving index 0, or by comparing normalised extended keys in each multi_mr leaf?"
    why: "Fixing the panic in the library alone may move the abort into the wallet or turn it into a silently skipped address; the wallet needs a defined place where this descriptor is refused."
    targets: ["COD-bdk-hashcover-wallet-integration", "IMP-bdk-hashcover"]
    severity_guess: "low"
    suggested_kind: "lead-research"
---

## What the text says

The bdk-hashcover wallet's patched miniscript library (src/descriptor/mr.rs) requires the keys of a multi_mr leaf to be distinct and checks this when a descriptor is parsed. Its at_derivation_index (src/descriptor/mod.rs, lines 653-677) documents one error case only, a hardened index. The wallet calls it whenever it hands out or uses an address.

## The issue

This is about the bdk-hashcover wallet's fork of rust-miniscript, not the SHRINCS scheme. The parse-time check compares keys as written, so one extended key written twice (with and without a key origin) passes. After derivation both become the same key, the fork rebuilds the leaf, the check fails, and the derivation function treats that error as impossible and aborts the program.

## Does it matter

Low severity. The wallet accepts such a descriptor, then aborts on the first address, change or signing step. No transaction with a repeated key is built, nothing secret is exposed, and the descriptor comes from the wallet's own user. The harm is a crash on accepted input.

## What would fix it

Return the leaf error from the derivation functions instead of treating it as unreachable, or refuse the descriptor earlier: the P2MR sanity check or the wallet's descriptor check could compare each multi_mr leaf's keys after normalising their origin and path.

## Words I introduce

None.

## Technical details

All lines are in SatoshiPortal/bdk-hashcover, branch miniscript at `6db34cb14f8b40e9a9603f52b5036f554a472d39` (miniscript pin), unless marked "wallet" (branch master at `30a15c6995f0318682f0fbda78baf60ad2d5305c`). Every file blob matches the pin records.

1. **Parse-time check compares descriptor keys as written.** `MrTreeLeaf::new` (`src/descriptor/mr.rs:741-747`) runs `check_multi_leaf` (`mr.rs:320-334`; duplicate test at 328-331) on `MrTreeKey<DescriptorPublicKey>`. `DescriptorPublicKey` and `DescriptorXKey` derive `PartialEq` over origin, xkey, derivation path and wildcard (`src/descriptor/key.rs:20-71`). So `multi_mr(1,[deadbeef/0]XPUB/0/*,XPUB/0/*)` is accepted. `XPUB/0/*` alongside the `/0` child xpub with `/*` is also accepted.

2. **No concrete tree is built for wildcard keys at parse time.** `Mr::from_tree_node` (`mr.rs:945-970`) calls `try_concrete()` at line 968. `try_concrete` (`mr.rs:831-838`) converts each key through `DefiniteDescriptorKey::from_str`. That rejects wildcard, multipath and hardened-step keys (`key.rs:1063-1069`, `1092-1101`), so `try_concrete` returns `Ok(None)` and the descriptor parses with `concrete: None`.

3. **Derivation keeps the origin and only extends the path.** `DescriptorPublicKey::at_derivation_index` (`key.rs:659-683`) keeps `origin` and appends the index. Both spellings in item 1 therefore name the same BIP32 child at every index. The x-only key is taken as `XOnlyPublicKey::from(p.inner)` (`mr.rs:837`), so they collide as `MrKey::Ecc` values (`MrKey` derives `PartialEq`, `mr.rs:187`).

4. **Translation rebuilds and revalidates.** `Descriptor::at_derivation_index` (`src/descriptor/mod.rs:659-677`) calls `translate_pk`, which reaches `Mr::translate_pk` (`mr.rs:1114-1121`). `MrTreeNode::translate_pk` (`mr.rs:869-887`) rebuilds leaves without a check. Then `Mr::from_tree_node(tree)` runs `try_concrete` again, now on `DefiniteDescriptorKey`s. `build_concrete` (`mr.rs:802-829`) calls `MrLeaf::multi(k, keys)?` at line 820. `MrLeaf::multi` (`mr.rs:368-371`) calls `check_multi_leaf`, which returns `Error::Unexpected("duplicate key … in multi_mr")`.

5. **The error is wrapped as an outer error, and that branch panics.** `Mr::translate_pk` maps the error with `TranslateErr::OuterError` (`mr.rs:1120`). `at_derivation_index` applies `.map_err(|e| e.expect_translator_err("No Context errors while translating"))` (`mod.rs:676`). `expect_translator_err` panics on `OuterError` (`src/lib.rs:352-359`). `Descriptor<DescriptorPublicKey>::derived_descriptor(secp, index)` (`mod.rs:711-717`) calls `at_derivation_index` first, so it aborts the same way.

6. **Second site in the library: the multipath split.** `into_single_descriptors` (`mod.rs:912-920`) uses `expect_translator_err("No Context errors possible")`. A pair such as `[fp]XPUB/<0;1>` and `XPUB/<0;1>` has no concrete tree at parse time, because multipath keys are rejected by `DefiniteDescriptorKey::new`. After one path is chosen, the keys are non-wildcard duplicates, so `from_tree_node` errors inside the translation and the same panic follows. The wallet refuses multipath descriptors (wallet `src/descriptor/mod.rs:326-332`), so this affects direct library users only.

7. **The wallet does not catch it first.** Wallet `check_wallet_descriptor` (wallet `src/descriptor/mod.rs:305-340`) relies on `descriptor.sanity_check()` to find duplicate keys. For `Mr`, `sanity_check` always returns `Ok(())` (`mr.rs:1049`). The wallet derives indices in many places, for example wallet `src/wallet/mod.rs:2023-2026` (PSBT input update, `.expect("child can't be hardened")`) and `2733-2736` (change descriptor, `.expect("should be valid derivation index")`), plus lines 1799, 1841, 2068, 2823 and 3445. The panic comes from inside `at_derivation_index`, so even the call sites that use `.ok()` abort.

8. **Cases that return an error instead.** Non-wildcard keys get a concrete tree at parse time. Examples are the single keys `02X` and `03X`, or `[fp]X` and `X`. For these, the collision comes back as an ordinary parse error from `from_tree_node`. `Descriptor<DefiniteDescriptorKey>::derived_descriptor` (`mod.rs:948-973`) cannot hit a new duplicate on its own, because its keys are already concrete.

9. **Difference from upstream.** In upstream rust-miniscript, the repeated-key check belongs to Miniscript analysis and is not rerun when keys are translated. So the "no context errors" assumption in `at_derivation_index` holds there. The fork's `Mr::translate_pk` revalidates the whole tree, and that breaks the assumption.

## Method

Static reading of the pinned files listed above, fetched read-only at the pinned commits with their git blob hashes checked against the pin records. No code from the target was built or run (protocol F2). Search of findings/ and graveyard/ on upstream main found no prior record on this node.

A claude-opus-5-5 subagent read the sources and drafted this record. Main-agent re-check (verified, not overruled): the main agent read src/descriptor/mod.rs lines 659-677, src/lib.rs lines 352-359 and src/descriptor/mr.rs lines 320-334, 815-822, 960-970, 1049 and 1112-1122 on the miniscript branch at 6db34cb14f8b40e9a9603f52b5036f554a472d39 and confirmed the duplicate check reruns inside translate_pk and its error reaches expect_translator_err, which panics.
