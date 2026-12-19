import http from 'k6/http';
import { check, sleep } from 'k6';

const payload = JSON.parse(open('/scripts/sample_request.json'));

export const options = {
  stages: [
  { duration: '20s', target: 5 },
  { duration: '30s', target: 10 },
  { duration: '30s', target: 15 },
  { duration: '20s', target: 0 },
],
  thresholds: {
  http_req_failed: ['rate<0.01'],
  http_req_duration: ['p(95)<1000'],
},
};

export default function () {
  const res = http.post(
    'http://churn-api.default.svc.cluster.local:8000/predict',
    JSON.stringify(payload),
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(res, {
    'status is 200': (r) => r.status === 200,
  });

  sleep(0.1);
}