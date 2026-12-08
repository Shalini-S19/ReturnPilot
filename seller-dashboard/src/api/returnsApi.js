import axios from "axios";
import { mockReturns } from "../mock/returns";

const USE_MOCK = import.meta.env.VITE_USE_MOCK === "true";
const API_URL = import.meta.env.VITE_API_URL;

const delay = (ms = 300) => new Promise((resolve) => setTimeout(resolve, ms));

// a copy of the fake data that we can change while the app runs
let returnsData = [...mockReturns];

export async function getReturns(status = "") {
  if (USE_MOCK) {
    await delay();
    return status ? returnsData.filter((r) => r.status === status) : returnsData;
  }
  const res = await axios.get(`${API_URL}/api/returns`, {
    params: status ? { status } : {},
  });
  return res.data;
}

export async function getReturnById(id) {
  if (USE_MOCK) {
    await delay();
    return returnsData.find((r) => r.id === Number(id));
  }
  const res = await axios.get(`${API_URL}/api/returns/${id}`);
  return res.data;
}

export async function decideReturn(id, decision, note = "") {
  if (USE_MOCK) {
    await delay();
    const item = returnsData.find((r) => r.id === Number(id));
    item.status = decision; // "approved" or "rejected"
    item.refund_status = decision === "approved" ? "pending" : "none";
    return item;
  }
  const res = await axios.patch(`${API_URL}/api/returns/${id}/decision`, {
    decision,
    note,
  });
  return res.data;
}

export async function getSummary() {
  if (USE_MOCK) {
    await delay();
    return {
      total_returns: returnsData.length,
      pending: returnsData.filter((r) => r.status === "requested").length,
      approved: returnsData.filter((r) => r.status === "approved").length,
      rejected: returnsData.filter((r) => r.status === "rejected").length,
      total_refund_amount: returnsData
        .filter((r) => r.refund_status === "completed")
        .reduce((sum, r) => sum + r.amount, 0),
    };
  }
  const res = await axios.get(`${API_URL}/api/analytics/summary`);
  return res.data;
}

export async function getReasonStats() {
  if (USE_MOCK) {
    await delay();
    const counts = {};
    returnsData.forEach((r) => {
      counts[r.reason] = (counts[r.reason] || 0) + 1;
    });
    return Object.entries(counts).map(([reason, count]) => ({ reason, count }));
  }
  const res = await axios.get(`${API_URL}/api/analytics/reasons`);
  return res.data;
}