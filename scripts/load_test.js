import http from 'k6/http';
import { check } from 'k6';

export const options = {
  stages: [
    { duration: '15s', target: 5 },
    { duration: '60s', target: 15 },
    { duration: '15s', target: 0 },
  ],
};

export default function () {
  const payload = JSON.stringify({
    tenure_months: 12,
    monthly_charges: 70.0,
    contract: 'month-to-month',
    internet_service: 'fiber',
    support_calls: 3,
  });

  const response = http.post(
    'http://localhost:8000/predict',
    payload,
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(response, {
    'status is 200': (r) => r.status === 200,
  });
}
