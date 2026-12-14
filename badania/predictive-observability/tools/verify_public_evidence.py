#!/usr/bin/env python3
"""Recount pinned public evidence without network access or model execution.

Usage:
    python tools/verify_public_evidence.py --source-root /path/to/snapshots --output /path/to/recount.json
    python tools/verify_public_evidence.py --list-sources

The source root contains three repository-name subdirectories checked out at the
commits in SOURCE_SNAPSHOTS. Only the 29 listed data artifacts are read. SHA-256
and Git blob identities are checked before parsing. This is an artifact recount,
not training, inference, a new laboratory experiment, or a full reproduction.
Requires Python 3.9+ and the standard library only.
"""

import argparse
import csv
import gzip
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path


SOURCE_SNAPSHOTS = {'ai-observability-cyclometer': '3126a7059e9420461f9697f35c01369f6e492d2b',
 'do-t-log-observatory': '1ce449f2d9706f8e92b4e5eb9b16e2da44989a7a',
 'do-t-semantic-cyclometer': '98762b6fcec335c9ca3340ed5956e42c76e6fe48'}

# Pinned bytes fetched from the public snapshots through GitHub and checked
# against their Git blob identifiers during preparation of chapters 13--16.
EXPECTED_FILES = {'ai-observability-cyclometer/validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json': {'bytes': 39872,
                                                                                                                       'git_blob_sha': 'c07ca21d34ad58aa80f58347c08f4d96409d699f',
                                                                                                                       'sha256': 'abcf838469db401d403f8419311d8fda173dbcd199cbf70671a5df119c234298'},
 'ai-observability-cyclometer/validation/evidence/metastructure-20261214/development/model-calibration-2/episodes.jsonl': {'bytes': 67815,
                                                                                                                           'git_blob_sha': 'f68c495856f70898d1a7ba615e7956177f81c3f8',
                                                                                                                           'sha256': '4fa0789fb6412718ad0b726a3bed846544953629f096458b1dd9180e842e895e'},
 'ai-observability-cyclometer/validation/evidence/metastructure-20261214/development/model-calibration-2/summary.json': {'bytes': 311,
                                                                                                                         'git_blob_sha': 'c13fcc28f1a455126b9bd4ba7a893c60c1bc87c7',
                                                                                                                         'sha256': '7d1be68e39896e8a8ffb9f747274a68164939cc3b4419bd84feeb8b85d0f3b5a'},
 'ai-observability-cyclometer/validation/evidence/metastructure-20261214/development/progression-dev-3/metrics.json': {'bytes': 3166,
                                                                                                                       'git_blob_sha': '50787f22c8c144373b2f2f48ae2769edfec0e3b2',
                                                                                                                       'sha256': 'f20a5fe9f009b4792ccea0d644ecb509867e4d7ab25c0ddb6b35822351c30fb5'},
 'ai-observability-cyclometer/validation/evidence/metastructure-20261214/development/progression-dev-3/summary.json': {'bytes': 9002,
                                                                                                                       'git_blob_sha': '1672e8b1505dff05ad2ca27b68e5b82417b06a5e',
                                                                                                                       'sha256': '9354caf582e72a1127f4af579ecfa6661e7ccf0fee79bc1905b3d4f30801fdff'},
 'do-t-log-observatory/evidence/bgl-key.csv.gz': {'bytes': 11340,
                                                  'git_blob_sha': '38a1e1ebf56a6be4ec8404318be4d25864696ddc',
                                                  'sha256': '7e934519abedea490678537940ae1fc322b54458310e27ae4cc7f0e69a7f9478'},
 'do-t-log-observatory/evidence/bgl-predictions.csv.gz': {'bytes': 13437,
                                                          'git_blob_sha': '38a47e22285ed5a2bb82112dd9005a6e3c003370',
                                                          'sha256': '8c040d6670a8954f322c113d38fe3fbf6873700c39ebd55113f913139a88d8f6'},
 'do-t-log-observatory/evidence/bgl-scores.json': {'bytes': 11328,
                                                   'git_blob_sha': 'df76d98f32a2c886fb0ee268133df912788a2f47',
                                                   'sha256': 'ac71b535ee83fea966a97e0a07752f2ccaa55150b9b505b96d934a5831e70670'},
 'do-t-log-observatory/evidence/certificate/bgl.json': {'bytes': 528,
                                                        'git_blob_sha': '60dba15ab04138cdc2c1030dcff9064773a30872',
                                                        'sha256': '9fad8f10565b637d3f42b1ddbce9fbc7f5684310c3af28e9a5bc2ced32cfe341'},
 'do-t-log-observatory/evidence/certificate/hadoop.json': {'bytes': 449,
                                                           'git_blob_sha': 'e4d4ee68e578f919288809eb529099c29783f15c',
                                                           'sha256': '96780bfbdaa0b265fc7ba986e3ea684f4bc386c62b159c632eb5ab11185057a6'},
 'do-t-log-observatory/evidence/certificate/hdfs.json': {'bytes': 498,
                                                         'git_blob_sha': '7476a2fcdddb564e0084801afa066364b0d4e06f',
                                                         'sha256': '87ebc3bf5e5725908b0f0d7c03e49cafcee442242a69cf3b0b304824580deab0'},
 'do-t-log-observatory/evidence/hadoop-key.csv.gz': {'bytes': 230,
                                                     'git_blob_sha': '6365eecc78ae32fbb2cd15fbcbb7dff1b1693333',
                                                     'sha256': '3f2d48d1a61c145e51b324a5d7d385fc256f9cc31249cb39b53f7227882fe607'},
 'do-t-log-observatory/evidence/hadoop-predictions.csv.gz': {'bytes': 215,
                                                             'git_blob_sha': '8b6ed4028bf4b2bcf06b52d2cae0c2bedab35910',
                                                             'sha256': 'f5c8dbe9e6f8f802d4de557a2d09113bd0e2a191983c97f74412f73ffde7b721'},
 'do-t-log-observatory/evidence/hadoop-scores.json': {'bytes': 2520,
                                                      'git_blob_sha': '0ffc0c3d735f3c05a15b4a25395d542cdd2b186a',
                                                      'sha256': '7a8406511fd017e2d63c7d25810f32c6e5de2a23810a10ff3471d00daf338dc4'},
 'do-t-log-observatory/evidence/hdfs-key.csv.gz': {'bytes': 33895,
                                                   'git_blob_sha': '5406ab99a5f6858a0f4087b3731e999df264c1d1',
                                                   'sha256': 'c38ba59b7c808af79c276a03f6f1c23b7772397685b382f19e7aa50233195f71'},
 'do-t-log-observatory/evidence/hdfs-predictions.csv.gz': {'bytes': 39502,
                                                           'git_blob_sha': '358379b289500a7e828820a66abaa0dd4658d5f1',
                                                           'sha256': '54ca5bccc6d61ce199cf27c30e36106ac47412a66b55f57ef892094373999042'},
 'do-t-log-observatory/evidence/hdfs-scores.json': {'bytes': 3864,
                                                    'git_blob_sha': 'fbda343edd9284a79e1ed135ccd4e0a825ec057c',
                                                    'sha256': '9e6ad030b2be6adff4eec1c055300251d4d7f1f50e1c91c1ac1f6ef4e03062fb'},
 'do-t-semantic-cyclometer/cycle16/results/scores.json': {'bytes': 45545,
                                                          'git_blob_sha': 'a910d88fa120a8c7867a3b941e8eb4ba7fe50bdf',
                                                          'sha256': '8c8525044d3771e572976724ac7945d1a65217d255236e3c3a01b638ba384df6'},
 'do-t-semantic-cyclometer/cycle16/results_B/scores.json': {'bytes': 33711,
                                                            'git_blob_sha': '46b0b1da03422c66a4c2217e0829cae79da0cfd2',
                                                            'sha256': 'b409b0774510b60eb38434cdbff2dcd80368caaf47c299bd23e0cb6ddde39026'},
 'do-t-semantic-cyclometer/cycle16/results_C/confusion.csv': {'bytes': 2921,
                                                              'git_blob_sha': 'a5f2e6720c4031211d205e71b7af122be247a605',
                                                              'sha256': '379429d1e5ecbade1c43bf3225afbacc5e9756b7d8ac99a61d26fa4191201ba6'},
 'do-t-semantic-cyclometer/cycle16/results_C/groups.csv': {'bytes': 1698,
                                                           'git_blob_sha': '54b5b6cc78e26523d27567a75aab9e7967369a7d',
                                                           'sha256': '2ec7c1bfb89d8cacdfa72af73d6a8fc53ee14cf02761794281577d0ff9cfa142'},
 'do-t-semantic-cyclometer/cycle16/results_C/panels.csv': {'bytes': 5776,
                                                           'git_blob_sha': '28b680bfa75694dad8e3d524dc5872fc75decf11',
                                                           'sha256': '437ceecedc55cf891658ab26b4207a03f5ab15debcae489063fd464293e34a68'},
 'do-t-semantic-cyclometer/cycle16/results_C/scores.json': {'bytes': 33440,
                                                            'git_blob_sha': '3bcbb5cd8473cadcc61e7c5650de3c5c6557eef1',
                                                            'sha256': '453e7683c8a032dc3a4ad1a67b7e8b0630b3bd160bea58af1cca5cac2d420d85'},
 'do-t-semantic-cyclometer/cycle16/results_C/timing_and_audit.json': {'bytes': 2910,
                                                                      'git_blob_sha': '3764040e9a312a2e682bbd2c34017bdca1b6072e',
                                                                      'sha256': 'f51ed1263449fbdd45117fad5c1f7608275981f3288a5f5700bb4ef2d459398f'},
 'do-t-semantic-cyclometer/evidence/reprodukcja-publiczna.json': {'bytes': 3530,
                                                                  'git_blob_sha': '4e1c004d714e20d59bb07acb0c05d99ea661023f',
                                                                  'sha256': '621b18bea91155f98dbc15ac59a110eb96819abffa6e3a36f6b669c385c82714'},
 'do-t-semantic-cyclometer/evidence/texas/key.csv': {'bytes': 15014,
                                                     'git_blob_sha': 'a7af5ec3fa435ccf2f564625d447bb617a950bf1',
                                                     'sha256': '2457323b74634f055c67ceb5719f831345160d63f3cb7b7f74b7b15fffbd72ef'},
 'do-t-semantic-cyclometer/evidence/texas/predictions.csv': {'bytes': 5942,
                                                             'git_blob_sha': 'f9e5029d5a5825c7bf80e9c1dfe0c7e520b7af36',
                                                             'sha256': '330de90be13437d4ff98fc11a85c8bce2fb21d33cc1e3ce2190b30938a304161'},
 'do-t-semantic-cyclometer/evidence/texas/scores.json': {'bytes': 4844,
                                                         'git_blob_sha': '7e791c88917680d4d502cdf773aed28dc943c668',
                                                         'sha256': 'dd5d3443520234325f4c0d3868559921b177fdf6291b011bc7f48edaacd8ccc5'},
 'do-t-semantic-cyclometer/evidence/zilina.json': {'bytes': 2450,
                                                   'git_blob_sha': 'ebf50afe7ab548be5b5cae1d723e7137d6fa159a',
                                                   'sha256': 'fd593f999fba7e5ebee1bd762f3f6e8cf160329ba87a4fd77efba4ed45472fe1'}}


class VerificationError(Exception):
    """The input does not match the pinned artifact or a recount invariant."""


def describe_source(relative):
    repository, path = relative.split("/", 1)
    head = SOURCE_SNAPSHOTS[repository]
    return {
        "repo": "DonkeyJJLove/" + repository,
        "head": head,
        "path": path,
        "url": f"https://github.com/DonkeyJJLove/{repository}/blob/{head}/{path}",
        **EXPECTED_FILES[relative],
    }


class EvidenceReader:
    def __init__(self, source_root):
        self.root = source_root
        self.cache = {}

    def read_bytes(self, repository, path):
        relative = repository + "/" + path
        if relative not in EXPECTED_FILES:
            raise VerificationError("Unpinned input: " + relative)
        if relative in self.cache:
            return self.cache[relative]
        try:
            data = (self.root / relative).read_bytes()
        except OSError as error:
            raise VerificationError(f"Cannot read {relative}: {error.strerror}") from error
        expected = EXPECTED_FILES[relative]
        digest = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(
            b"blob " + str(len(data)).encode() + b"\0" + data,
            usedforsecurity=False,
        ).hexdigest()
        if len(data) != expected["bytes"] or digest != expected["sha256"] or blob != expected["git_blob_sha"]:
            raise VerificationError("Pinned file identity mismatch: " + relative)
        self.cache[relative] = data
        return data

    def read_text(self, repository, path):
        return self.read_bytes(repository, path).decode("utf-8")

    def read_json(self, repository, path):
        return json.loads(self.read_text(repository, path))

    def read_csv(self, repository, path):
        data = self.read_bytes(repository, path)
        if path.endswith(".gz"):
            data = gzip.decompress(data)
        return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))

    def manifest(self):
        if set(self.cache) != set(EXPECTED_FILES):
            raise VerificationError("Not every declared input was checked")
        return [describe_source(relative) for relative in sorted(self.cache)]


def confusion(rows, key, column="decision", label="label"):
    counts = Counter((int(key[row["unit"]][label]), int(row[column])) for row in rows)
    return dict(n=len(rows), tn=counts[0, 0], fp=counts[0, 1], fn=counts[1, 0], tp=counts[1, 1])


def recount(source_root):
    reader = EvidenceReader(source_root)
    read_json = reader.read_json
    read_csv = reader.read_csv
    report = {'scope': 'Independent recount and consistency checks of published public artifacts only', 'new_model_or_runtime_execution': False, 'source_snapshot_date': '2026-12-14', 'checks': {}}
    log = 'do-t-log-observatory'
    for site in ('hdfs', 'bgl', 'hadoop'):
        pred = read_csv(log, f'evidence/{site}-predictions.csv.gz')
        keys = read_csv(log, f'evidence/{site}-key.csv.gz')
        key = {r['unit']: r for r in keys}
        if not len(key) == len(keys) == len(pred):
            raise VerificationError('Invariant failed: len(key) == len(keys) == len(pred)')
        if not {r['unit'] for r in pred} == set(key):
            raise VerificationError("Invariant failed: {r['unit'] for r in pred} == set(key)")
        scores = read_json(log, f'evidence/{site}-scores.json')
        calculated = {}
        for column in ('decision', 'full', 'v4', 'v8', 'v24', 'alternative', 'drop_fifth'):
            c = confusion(pred, key, column)
            if not all((scores['scores'][column][k] == v for k, v in c.items())):
                raise VerificationError("Invariant failed: all((scores['scores'][column][k] == v for k, v in c.items()))")
            calculated[column] = c
        if not all((r['decision'] == r['full'] for r in pred)):
            raise VerificationError("Invariant failed: all((r['decision'] == r['full'] for r in pred))")
        reads = sum((int(r['read']) for r in pred))
        available = sum((int(r['available']) for r in pred))
        units_saving = sum((int(r['available']) > int(r['read']) for r in pred))
        if not reads == scores['supplier_reads']:
            raise VerificationError("Invariant failed: reads == scores['supplier_reads']")
        if not available == scores['full_reads']:
            raise VerificationError("Invariant failed: available == scores['full_reads']")
        if not available - reads == scores['reads_saved']:
            raise VerificationError("Invariant failed: available - reads == scores['reads_saved']")
        if not units_saving == scores['units_with_savings']:
            raise VerificationError("Invariant failed: units_saving == scores['units_with_savings']")
        l2 = read_json(log, f'evidence/certificate/{site}.json')
        if not all((l2['score'][k] == v for k, v in calculated['v24'].items())):
            raise VerificationError("Invariant failed: all((l2['score'][k] == v for k, v in calculated['v24'].items()))")
        if not l2['available'] - l2['reads'] == l2['saved']:
            raise VerificationError("Invariant failed: l2['available'] - l2['reads'] == l2['saved']")
        report['checks'][f'LOG_{site}_csv_recount'] = dict(status='PASS', calculated=calculated, reads=reads, available=available, saved=available - reads, saving_fraction=(available - reads) / available, preservation_disagreements=0, units_with_savings=units_saving, l2_score_matches_v24=True)
    aoc = 'ai-observability-cyclometer'
    root = 'validation/evidence/metastructure-20261214/development/'
    rows = read_json(aoc, root + 'progression-dev-3/metrics.json')
    summary = read_json(aoc, root + 'progression-dev-3/summary.json')
    streams = sorted({r['stream_id'] for r in rows})
    grid = {(r['stream_id'], r['checkpoint'], r['arm']): r for r in rows}
    if not len(grid) == len(rows) == len(streams) * 4 * 2 == 16:
        raise VerificationError('Invariant failed: len(grid) == len(rows) == len(streams) * 4 * 2 == 16')
    for cp in (0, 8, 32, 128):
        for arm, published in (('adaptive', 'candidate'), ('frozen', 'baseline')):
            subset = [grid[s, cp, arm] for s in streams]
            accuracy = sum((r['forecast_correct'] / r['forecast_total'] for r in subset)) / len(streams)
            if not abs(accuracy - summary['checkpoints'][str(cp)]['forecast'][published + '_macro_accuracy']) < 1e-14:
                raise VerificationError("Invariant failed: abs(accuracy - summary['checkpoints'][str(cp)]['forecast'][published + '_macro_accuracy']) < 1e-14")
            for r in subset:
                if not (r['decision_equal'] and r['eligible']):
                    raise VerificationError("Invariant failed: r['decision_equal'] and r['eligible']")
                if not r['forecast_correct'] <= r['forecast_made'] <= r['forecast_total']:
                    raise VerificationError("Invariant failed: r['forecast_correct'] <= r['forecast_made'] <= r['forecast_total']")
            for metric in ('bytes', 'cpu_ns'):
                mean = sum((r[metric] for r in subset)) / len(streams)
                if not mean == summary['checkpoints'][str(cp)][metric][published + '_mean']:
                    raise VerificationError("Invariant failed: mean == summary['checkpoints'][str(cp)][metric][published + '_mean']")
    report['checks']['AOC_progression_grid'] = dict(status='PASS', streams=len(streams), rows=len(rows), macro_accuracy_checkpoint0=summary['checkpoints']['0']['forecast']['candidate_macro_accuracy'], macro_accuracy_checkpoint128=summary['checkpoints']['128']['forecast']['candidate_macro_accuracy'], checkpoint128_bytes_saving=summary['checkpoints']['128']['bytes']['relative_saving'], checkpoint128_cpu_increase=-summary['checkpoints']['128']['cpu_ns']['relative_saving'])
    episodes = [json.loads(line) for line in reader.read_text(aoc, root + 'model-calibration-2/episodes.jsonl').splitlines()]
    states = Counter((row['model_call']['receipt']['status'] for row in episodes))
    calibration = read_json(aoc, root + 'model-calibration-2/summary.json')
    if not (states == calibration['status_counts'] and len(episodes) == calibration['real_model_calls'] == 4):
        raise VerificationError("Invariant failed: states == calibration['status_counts'] and len(episodes) == calibration['real_model_calls'] == 4")
    if not sum((row['model_call']['decision'] is None for row in episodes)) == 1:
        raise VerificationError("Invariant failed: sum((row['model_call']['decision'] is None for row in episodes)) == 1")
    report['checks']['AOC_calibration_episodes'] = dict(status='PASS', calls=4, status_counts=dict(states), phase=calibration['phase'], model_ranking_established=False)
    matrix = read_json(aoc, 'validation/evidence/adaptive-lab/docker-49176246871/run/perception-matrix/report.json')
    for case in matrix['cases']:
        r = case['receipt']
        for a, b in (('predictions', 'predictions'), ('matches', 'matches'), ('abstentions', 'abstentions')):
            if not sum((x[a] for x in case['prediction_bins'])) == r['predictor'][b]:
                raise VerificationError("Invariant failed: sum((x[a] for x in case['prediction_bins'])) == r['predictor'][b]")
        if not r['shown_event_count'] + r['omitted_event_count'] == 120:
            raise VerificationError("Invariant failed: r['shown_event_count'] + r['omitted_event_count'] == 120")
        saving = 1 - r['context_bytes'] / r['full_context_bytes']
        if not abs(saving - r['context_byte_reduction_fraction']) < 1e-06:
            raise VerificationError("Invariant failed: abs(saving - r['context_byte_reduction_fraction']) < 1e-06")
    if not matrix['cross_call_state']['cold_predictions'] == matrix['cross_call_state']['post_exposure_predictions']:
        raise VerificationError("Invariant failed: matrix['cross_call_state']['cold_predictions'] == matrix['cross_call_state']['post_exposure_predictions']")
    report['checks']['AOC_perception_matrix'] = dict(status='PASS', cases=len(matrix['cases']), case_summaries=[dict(case=x['case'], **x['receipt']) for x in matrix['cases']], cross_call_predictions_identical=True)
    sem = 'do-t-semantic-cyclometer'
    scores = read_json(sem, 'cycle16/results_C/scores.json')['C16C']
    panels = read_csv(sem, 'cycle16/results_C/panels.csv')
    groups = read_csv(sem, 'cycle16/results_C/groups.csv')
    cm = read_csv(sem, 'cycle16/results_C/confusion.csv')
    for panel in ('primary', 'historical'):
        published = scores[panel]['overall']
        p = next((r for r in panels if r['model'] == 'C16C' and r['panel'] == panel))
        for field in ('n', 'healthy_gauge', 'pressure_fp', 'changed_gauge', 'pressure_fn', 'leak_positive', 'leak_fp', 'leak_fn', 'right_source', 'joint', 'undecided'):
            if not int(p[field]) == published[field]:
                raise VerificationError('Invariant failed: int(p[field]) == published[field]')
            if not sum((int(r[field]) for r in groups if r['model'] == 'C16C' and r['panel'] == panel)) == published[field]:
                raise VerificationError("Invariant failed: sum((int(r[field]) for r in groups if r['model'] == 'C16C' and r['panel'] == panel)) == published[field]")
        selected = [r for r in cm if r['model'] == 'C16C' and r['panel'] == panel]
        if not sum((sum((int(r[c]) for c in ('none', 'PS1', 'PS2', '?', 'other'))) for r in selected)) == published['n']:
            raise VerificationError("Invariant failed: sum((sum((int(r[c]) for c in ('none', 'PS1', 'PS2', '?', 'other'))) for r in selected)) == published['n']")
        if not sum((int(r[r['fault']]) for r in selected)) == published['right_source']:
            raise VerificationError("Invariant failed: sum((int(r[r['fault']]) for r in selected)) == published['right_source']")
    timing = read_json(sem, 'cycle16/results_C/timing_and_audit.json')['timing']['primary']
    calculated_time = (timing['n'] * 12 + timing['requests'] * 12) / timing['n']
    if not abs(calculated_time - timing['mean_s']) < 1e-14:
        raise VerificationError("Invariant failed: abs(calculated_time - timing['mean_s']) < 1e-14")
    report['checks']['SEM_C16C_aggregate_crosscheck'] = dict(status='PASS', scope='JSON versus panels, groups and confusion CSV; not replay of source measurements', n=419, mean_observation_seconds=calculated_time)
    pred = read_csv(sem, 'evidence/texas/predictions.csv')
    keys = read_csv(sem, 'evidence/texas/key.csv')
    key = {r['id']: r for r in keys}
    if not (len(key) == len(keys) == len(pred) == 400 and set(key) == {r['id'] for r in pred}):
        raise VerificationError("Invariant failed: len(key) == len(keys) == len(pred) == 400 and set(key) == {r['id'] for r in pred}")
    joined = []
    for r in pred:
        joined.append({**key[r['id']], **r})
    expected = read_json(sem, 'evidence/texas/scores.json')
    texas = {}
    for panel in ('primary', 'paired'):
        rows = [r for r in joined if r['panel'] == panel]
        nominal = [r for r in rows if int(r['sensor']) == 0]
        changed = [r for r in rows if int(r['sensor']) != 0]
        observed = dict(n=len(rows), pressure_fp=[sum((int(r['alarm']) for r in nominal)), len(nominal)], detection=[sum((int(r['alarm']) for r in changed)), len(changed)], attribution=[sum((r['source'] == r['sensor'] for r in changed)), len(changed)], exact=[sum((r['source'] == r['sensor'] and r['pred_leak'] == r['leak'] for r in rows)), len(rows)])
        if not all((expected['scores'][panel]['all'][k] == v for k, v in observed.items())):
            raise VerificationError("Invariant failed: all((expected['scores'][panel]['all'][k] == v for k, v in observed.items()))")
        texas[panel] = observed
    report['checks']['SEM_Texas_csv_recount'] = dict(status='PASS', panels=texas)
    receipt = read_json(sem, 'evidence/reprodukcja-publiczna.json')
    matched = []
    selected = {'a': ('cycle16/results', ['scores.json']), 'b': ('cycle16/results_B', ['scores.json']), 'c': ('cycle16/results_C', ['scores.json', 'panels.csv', 'groups.csv', 'confusion.csv']), 'external': ('evidence', ['texas/predictions.csv', 'texas/key.csv', 'texas/scores.json', 'zilina.json'])}
    for group, (prefix, filenames) in selected.items():
        for filename in filenames:
            data = reader.read_bytes(sem, prefix + '/' + filename)
            if not hashlib.sha256(data).hexdigest() == receipt['comparisons'][group][filename]:
                raise VerificationError("Invariant failed: hashlib.sha256(data).hexdigest() == receipt['comparisons'][group][filename]")
            matched.append(prefix + '/' + filename)
    report['checks']['SEM_historical_receipt_digest_subset'] = dict(status='PASS', matched_files=matched, source_commit=receipt['checked_out_commit'], new_reproduction=False)
    report['overall_status'] = 'PASS'
    report['source_manifest'] = reader.manifest()
    report['source_snapshots'] = SOURCE_SNAPSHOTS
    report['python_version'] = sys.version.split()[0]
    report['verifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return report



def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source-root", type=Path, help="Directory containing the three pinned repository-name subdirectories")
    parser.add_argument("--output", type=Path, help="Write the JSON receipt here; otherwise write it to standard output")
    parser.add_argument("--list-sources", action="store_true", help="Print the exact public source manifest without reading inputs")
    args = parser.parse_args(argv)
    if args.list_sources:
        result = {"source_snapshots": SOURCE_SNAPSHOTS, "source_manifest": [describe_source(p) for p in sorted(EXPECTED_FILES)]}
    else:
        if args.source_root is None:
            parser.error("--source-root is required unless --list-sources is used")
        try:
            result = recount(args.source_root)
        except (VerificationError, ValueError, KeyError, TypeError, UnicodeError, OSError) as error:
            result = {
                "overall_status": "FAIL",
                "scope": "Independent recount of pinned public artifacts only",
                "new_model_or_runtime_execution": False,
                "error": str(error),
                "source_snapshots": SOURCE_SNAPSHOTS,
            }
    text = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if args.output is None:
        sys.stdout.write(text)
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        print(json.dumps({"status": result.get("overall_status", "SOURCE_MANIFEST"), "checks": len(result.get("checks", {})), "source_files": len(result.get("source_manifest", []))}))
    return 1 if result.get("overall_status") == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
