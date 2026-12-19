import http from 'k6/http';
import { check, sleep } from 'k6';

const payload = JSON.parse(open('../sample_request.json'));

export const options = {
  stages: [
    { duration: '30s', target: 10 },
    { duration: '30s', target: 30 },
    { duration: '60s', target: 50 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<1000'],
  },
};

export default function () {
  const response = http.post(
    'http://host.docker.internal:8003/predict',
    JSON.stringify(payload),
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(response, {
    'status is 200': (r) => r.status === 200,
  });

  sleep(0.1);
}